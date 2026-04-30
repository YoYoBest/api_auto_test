#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

IGNORED_DIRS = {
    ".git",
    ".idea",
    ".next",
    ".venv",
    "__pycache__",
    "bin",
    "build",
    "coverage",
    "dist",
    "node_modules",
    "obj",
    "out",
    "target",
    "venv",
}
SOURCE_EXTENSIONS = {".java", ".kt", ".py", ".js", ".jsx", ".ts", ".tsx", ".cs"}
MAX_FILE_SIZE_BYTES = 2 * 1024 * 1024
HTTP_METHODS = ("GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS", "HEAD", "ANY")


@dataclass(frozen=True)
class ApiRecord:
    method: str
    path: str
    framework: str
    source_file: str
    line: int
    handler: str = ""
    controller: str = ""
    summary: str = ""
    confidence: str = "medium"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract API definitions from source code.")
    parser.add_argument("--source", required=True, help="Source repository root to scan.")
    parser.add_argument("--out", required=True, help="Output directory for Markdown and JSON files.")
    return parser.parse_args()


def read_text(path: Path) -> str:
    for encoding in ("utf-8", "utf-8-sig", "gbk", "cp936"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="latin-1")


def iter_source_files(source_dir: Path) -> Iterable[Path]:
    for path in source_dir.rglob("*"):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() not in SOURCE_EXTENSIONS:
            continue
        if path.stat().st_size > MAX_FILE_SIZE_BYTES:
            continue
        yield path


def normalize_path(value: str) -> str:
    cleaned = (value or "").strip().strip(",")
    cleaned = cleaned.strip('"').strip("'").strip("`")
    cleaned = cleaned.replace("\\", "/")
    if not cleaned:
        return "/"
    if cleaned.startswith("http://") or cleaned.startswith("https://"):
        return cleaned
    parts = [part for part in cleaned.split("/") if part]
    return "/" + "/".join(parts) if parts else "/"


def join_paths(prefix: str, route: str) -> str:
    prefix_norm = normalize_path(prefix or "")
    route_norm = normalize_path(route or "")
    if prefix_norm == "/" and route_norm == "/":
        return "/"
    if prefix_norm == "/":
        return route_norm
    if route_norm == "/":
        return prefix_norm
    return normalize_path(prefix_norm.rstrip("/") + "/" + route_norm.lstrip("/"))


def unique_preserve(values: Iterable[str]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result


def looks_like_route_literal(value: str) -> bool:
    probe = value.strip()
    lowered = probe.lower()
    if not probe:
        return True
    if any(token in lowered for token in ("application/", "text/", "charset", "utf-")):
        return False
    if probe.startswith(("http://", "https://")):
        return False
    if any(ch.isspace() for ch in probe):
        return False
    return True


def extract_quoted_values(text: str) -> list[str]:
    raw = re.findall(r'"([^"]*)"|\'([^\']*)\'|`([^`]*)`', text)
    values = []
    for groups in raw:
        value = next((item for item in groups if item is not None), "")
        if looks_like_route_literal(value):
            values.append(value)
    return values


def method_priority(method: str) -> int:
    try:
        return HTTP_METHODS.index(method)
    except ValueError:
        return len(HTTP_METHODS)


def add_record(
    records: list[ApiRecord],
    source_root: Path,
    path: Path,
    framework: str,
    method: str,
    route: str,
    line: int,
    handler: str = "",
    controller: str = "",
    confidence: str = "medium",
) -> None:
    resolved_route = normalize_path(route)
    relative = path.resolve().relative_to(source_root.resolve()).as_posix()
    summary = handler or controller or path.stem
    records.append(
        ApiRecord(
            method=method.upper(),
            path=resolved_route,
            framework=framework,
            source_file=relative,
            line=max(1, line),
            handler=handler,
            controller=controller,
            summary=summary,
            confidence=confidence,
        )
    )


def parse_java_paths(annotation: str) -> list[str]:
    paths: list[str] = []
    explicit_matches = re.findall(r"(?:value|path)\s*=\s*(\{[^}]*\}|[^,)]+)", annotation, re.DOTALL)
    for match in explicit_matches:
        paths.extend(extract_quoted_values(match))
    if not paths:
        paths = extract_quoted_values(annotation)
    return unique_preserve(paths or [""])


def parse_java_methods(annotation: str) -> list[str]:
    annotation_name = re.search(r"@(\w+)", annotation)
    if not annotation_name:
        return ["ANY"]
    name = annotation_name.group(1)
    direct = {
        "GetMapping": ["GET"],
        "PostMapping": ["POST"],
        "PutMapping": ["PUT"],
        "DeleteMapping": ["DELETE"],
        "PatchMapping": ["PATCH"],
    }
    if name in direct:
        return direct[name]
    methods = re.findall(r"RequestMethod\.(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)", annotation)
    return unique_preserve(methods or ["ANY"])


def parse_spring_file(path: Path, source_root: Path, text: str) -> list[ApiRecord]:
    if "@RequestMapping" not in text and "@GetMapping" not in text and "@PostMapping" not in text:
        return []
    records: list[ApiRecord] = []
    lines = text.splitlines()
    pending_annotations: list[tuple[str, int]] = []
    class_prefixes = [""]
    class_name = path.stem
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped.startswith("@"):
            start_line = i + 1
            annotation_lines = [stripped]
            balance = stripped.count("(") - stripped.count(")")
            while balance > 0 and i + 1 < len(lines):
                i += 1
                next_line = lines[i].strip()
                annotation_lines.append(next_line)
                balance += next_line.count("(") - next_line.count(")")
            pending_annotations.append((" ".join(annotation_lines), start_line))
        elif re.search(r"\bclass\s+\w+", stripped):
            class_match = re.search(r"\bclass\s+(\w+)", stripped)
            if class_match:
                class_name = class_match.group(1)
            class_annotations = [ann for ann, _line in pending_annotations if "@RequestMapping" in ann]
            extracted = []
            for annotation in class_annotations:
                extracted.extend(parse_java_paths(annotation))
            class_prefixes = unique_preserve(extracted or [""])
            pending_annotations.clear()
        elif "(" in stripped and pending_annotations:
            signature = stripped
            lookahead = i
            while lookahead + 1 < len(lines) and ")" not in signature and lookahead - i < 3:
                lookahead += 1
                signature += " " + lines[lookahead].strip()
            method_match = re.search(r"\b([A-Za-z_]\w*)\s*\(", signature)
            if method_match:
                handler_name = method_match.group(1)
                route_annotations = [(ann, line_no) for ann, line_no in pending_annotations if "Mapping" in ann]
                for annotation, line_no in route_annotations:
                    methods = parse_java_methods(annotation)
                    paths = parse_java_paths(annotation)
                    for prefix in class_prefixes:
                        for route in paths:
                            for method in methods:
                                add_record(
                                    records,
                                    source_root,
                                    path,
                                    "spring",
                                    method,
                                    join_paths(prefix, route),
                                    line_no,
                                    handler=f"{class_name}.{handler_name}",
                                    controller=class_name,
                                    confidence="high",
                                )
            pending_annotations.clear()
        elif stripped and not stripped.startswith("//"):
            pending_annotations.clear()
        i += 1
    return records


def extract_keyword_argument(text: str, name: str) -> list[str]:
    matches = re.findall(rf"{name}\s*=\s*(\[[^\]]*\]|\([^)]+\)|\{{[^}}]*\}}|[^,)]+)", text, re.DOTALL)
    values: list[str] = []
    for match in matches:
        values.extend(extract_quoted_values(match))
    return values


def parse_python_router_prefixes(text: str) -> tuple[dict[str, str], dict[str, str]]:
    router_prefixes: dict[str, str] = {}
    blueprint_prefixes: dict[str, str] = {}
    for match in re.finditer(r"(\w+)\s*=\s*APIRouter\((.*?)\)", text, re.DOTALL):
        var_name = match.group(1)
        prefixes = extract_keyword_argument(match.group(2), "prefix")
        router_prefixes[var_name] = prefixes[0] if prefixes else ""
    for match in re.finditer(r"(\w+)\s*=\s*Blueprint\((.*?)\)", text, re.DOTALL):
        var_name = match.group(1)
        prefixes = extract_keyword_argument(match.group(2), "url_prefix")
        blueprint_prefixes[var_name] = prefixes[0] if prefixes else ""
    return router_prefixes, blueprint_prefixes


def parse_python_decorator(
    decorator: str,
    router_prefixes: dict[str, str],
    blueprint_prefixes: dict[str, str],
) -> tuple[str, list[str], list[str], str]:
    fastapi_match = re.match(r"@(\w+)\.(get|post|put|delete|patch|options|head)\((.*)\)", decorator, re.DOTALL)
    if fastapi_match:
        owner, method, args = fastapi_match.groups()
        paths = extract_quoted_values(args)[:1] or [""]
        prefix = router_prefixes.get(owner, "")
        return "fastapi", [method.upper()], [join_paths(prefix, item) for item in paths], owner
    api_route_match = re.match(r"@(\w+)\.api_route\((.*)\)", decorator, re.DOTALL)
    if api_route_match:
        owner, args = api_route_match.groups()
        methods = extract_keyword_argument(args, "methods") or ["GET"]
        paths = extract_quoted_values(args)[:1] or [""]
        prefix = router_prefixes.get(owner, "")
        return "fastapi", [method.upper() for method in methods], [join_paths(prefix, item) for item in paths], owner
    flask_match = re.match(r"@(\w+)\.route\((.*)\)", decorator, re.DOTALL)
    if flask_match:
        owner, args = flask_match.groups()
        methods = extract_keyword_argument(args, "methods") or ["GET"]
        paths = extract_quoted_values(args)[:1] or [""]
        prefix = blueprint_prefixes.get(owner, "")
        return "flask", [method.upper() for method in methods], [join_paths(prefix, item) for item in paths], owner
    return "", [], [], ""


def parse_python_file(path: Path, source_root: Path, text: str) -> list[ApiRecord]:
    if "FastAPI" not in text and "APIRouter" not in text and ".route(" not in text and "Blueprint" not in text:
        return []
    router_prefixes, blueprint_prefixes = parse_python_router_prefixes(text)
    records: list[ApiRecord] = []
    lines = text.splitlines()
    pending_decorators: list[tuple[str, int]] = []
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped.startswith("@"):
            start_line = i + 1
            decorator_lines = [stripped]
            balance = stripped.count("(") - stripped.count(")")
            while balance > 0 and i + 1 < len(lines):
                i += 1
                next_line = lines[i].strip()
                decorator_lines.append(next_line)
                balance += next_line.count("(") - next_line.count(")")
            pending_decorators.append((" ".join(decorator_lines), start_line))
        elif re.match(r"(async\s+def|def)\s+([A-Za-z_]\w*)\s*\(", stripped):
            handler = re.match(r"(?:async\s+def|def)\s+([A-Za-z_]\w*)\s*\(", stripped).group(1)
            for decorator, line_no in pending_decorators:
                framework, methods, routes, owner = parse_python_decorator(
                    decorator, router_prefixes, blueprint_prefixes
                )
                if not framework:
                    continue
                for method in methods:
                    for route in routes:
                        add_record(
                            records,
                            source_root,
                            path,
                            framework,
                            method,
                            route,
                            line_no,
                            handler=handler,
                            controller=owner,
                            confidence="high",
                        )
            pending_decorators.clear()
        elif stripped and not stripped.startswith("#"):
            pending_decorators.clear()
        i += 1
    return records


def parse_nest_file(path: Path, source_root: Path, text: str) -> list[ApiRecord]:
    if "@Controller" not in text and "@Get" not in text and "@Post" not in text:
        return []
    records: list[ApiRecord] = []
    lines = text.splitlines()
    pending_decorators: list[tuple[str, int]] = []
    class_prefixes = [""]
    class_name = path.stem
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped.startswith("@"):
            start_line = i + 1
            decorator_lines = [stripped]
            balance = stripped.count("(") - stripped.count(")")
            while balance > 0 and i + 1 < len(lines):
                i += 1
                next_line = lines[i].strip()
                decorator_lines.append(next_line)
                balance += next_line.count("(") - next_line.count(")")
            pending_decorators.append((" ".join(decorator_lines), start_line))
        elif re.search(r"\bclass\s+\w+", stripped):
            class_match = re.search(r"\bclass\s+(\w+)", stripped)
            if class_match:
                class_name = class_match.group(1)
            controller_routes: list[str] = []
            for decorator, _line in pending_decorators:
                if decorator.startswith("@Controller"):
                    controller_routes.extend(extract_quoted_values(decorator))
            class_prefixes = unique_preserve(controller_routes or [""])
            pending_decorators.clear()
        elif "(" in stripped and pending_decorators:
            method_match = re.match(
                r"(?:public|private|protected|async|static|\s)*([A-Za-z_]\w*)\s*\(",
                stripped,
            )
            if method_match:
                handler_name = method_match.group(1)
                for decorator, line_no in pending_decorators:
                    route_match = re.match(r"@(Get|Post|Put|Delete|Patch|Options|Head|All)\((.*)\)", decorator)
                    if not route_match:
                        continue
                    method_name, args = route_match.groups()
                    methods = ["ANY"] if method_name == "All" else [method_name.upper()]
                    routes = extract_quoted_values(args)[:1] or [""]
                    for prefix in class_prefixes:
                        for route in routes:
                            for method in methods:
                                add_record(
                                    records,
                                    source_root,
                                    path,
                                    "nestjs",
                                    method,
                                    join_paths(prefix, route),
                                    line_no,
                                    handler=f"{class_name}.{handler_name}",
                                    controller=class_name,
                                    confidence="high",
                                )
            pending_decorators.clear()
        elif stripped and not stripped.startswith("//"):
            pending_decorators.clear()
        i += 1
    return records


def resolve_same_file_router_prefixes(text: str) -> dict[str, list[str]]:
    router_vars = set(re.findall(r"\b(?:const|let|var)\s+(\w+)\s*=\s*(?:express\.)?Router\s*\(", text))
    graph: dict[str, list[tuple[str, str]]] = defaultdict(list)
    incoming: Counter[str] = Counter()
    for match in re.finditer(
        r"(?P<owner>\w+)\.use\(\s*(?P<prefix>['\"`][^'\"`]*['\"`])\s*,\s*(?P<child>\w+)",
        text,
    ):
        owner = match.group("owner")
        child = match.group("child")
        prefix = match.group("prefix").strip("'\"`")
        graph[owner].append((child, prefix))
        incoming[child] += 1
    roots = {name for name in graph if name not in router_vars} | {name for name in router_vars if incoming[name] == 0}
    prefixes: dict[str, list[str]] = defaultdict(list)
    queue: deque[tuple[str, str]] = deque((root, "") for root in roots or {"app"})
    seen: set[tuple[str, str]] = set()
    while queue:
        owner, current_prefix = queue.popleft()
        if (owner, current_prefix) in seen:
            continue
        seen.add((owner, current_prefix))
        if owner in router_vars:
            prefixes[owner].append(current_prefix)
        for child, edge_prefix in graph.get(owner, []):
            queue.append((child, join_paths(current_prefix, edge_prefix)))
    for router_var in router_vars:
        prefixes[router_var] = unique_preserve(prefixes.get(router_var) or [""])
    return prefixes


def parse_express_file(path: Path, source_root: Path, text: str) -> list[ApiRecord]:
    lowered = text.lower()
    if "router." not in lowered and "app." not in lowered and ".route(" not in lowered:
        return []
    records: list[ApiRecord] = []
    router_prefixes = resolve_same_file_router_prefixes(text)
    router_vars = set(router_prefixes.keys())
    for match in re.finditer(
        r"(?P<owner>\w+)\.(?P<method>get|post|put|delete|patch|options|head)\(\s*(?P<path>['\"`][^'\"`]+['\"`])",
        text,
        re.IGNORECASE,
    ):
        owner = match.group("owner")
        method = match.group("method").upper()
        raw_path = match.group("path").strip("'\"`")
        line = text.count("\n", 0, match.start()) + 1
        prefixes = router_prefixes.get(owner, [""]) if owner in router_vars else [""]
        for prefix in prefixes:
            add_record(
                records,
                source_root,
                path,
                "express",
                method,
                join_paths(prefix, raw_path),
                line,
                handler=owner,
                controller=path.stem,
                confidence="medium",
            )
    for match in re.finditer(
        r"(?P<owner>\w+)\.route\(\s*(?P<path>['\"`][^'\"`]+['\"`])\s*\)",
        text,
        re.IGNORECASE,
    ):
        owner = match.group("owner")
        raw_path = match.group("path").strip("'\"`")
        line = text.count("\n", 0, match.start()) + 1
        chain_window = text[match.end() : match.end() + 600]
        methods = re.findall(r"\.\s*(get|post|put|delete|patch|options|head)\s*\(", chain_window, re.IGNORECASE)
        prefixes = router_prefixes.get(owner, [""]) if owner in router_vars else [""]
        for prefix in prefixes:
            for method in methods:
                add_record(
                    records,
                    source_root,
                    path,
                    "express",
                    method.upper(),
                    join_paths(prefix, raw_path),
                    line,
                    handler=owner,
                    controller=path.stem,
                    confidence="medium",
                )
    return records


def parse_csharp_route_values(attribute: str) -> list[str]:
    values = extract_keyword_argument(attribute, "template")
    if not values:
        values = extract_quoted_values(attribute)
    return unique_preserve(values or [""])


def parse_aspnet_file(path: Path, source_root: Path, text: str) -> list[ApiRecord]:
    if "[Http" not in text and "[Route" not in text and "[AcceptVerbs" not in text:
        return []
    records: list[ApiRecord] = []
    lines = text.splitlines()
    pending_attributes: list[tuple[str, int]] = []
    class_routes = [""]
    class_name = path.stem
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped.startswith("["):
            start_line = i + 1
            attribute_lines = [stripped]
            balance = stripped.count("[") - stripped.count("]")
            while balance > 0 and i + 1 < len(lines):
                i += 1
                next_line = lines[i].strip()
                attribute_lines.append(next_line)
                balance += next_line.count("[") - next_line.count("]")
            pending_attributes.append((" ".join(attribute_lines), start_line))
        elif re.search(r"\bclass\s+\w+", stripped):
            class_match = re.search(r"\bclass\s+(\w+)", stripped)
            if class_match:
                class_name = class_match.group(1)
            routes = []
            for attribute, _line in pending_attributes:
                if attribute.startswith("[Route"):
                    routes.extend(parse_csharp_route_values(attribute))
            class_routes = unique_preserve(routes or [""])
            pending_attributes.clear()
        elif "(" in stripped and pending_attributes:
            method_match = re.search(
                r"\b([A-Za-z_]\w*)\s*\(",
                stripped,
            )
            if method_match:
                handler_name = method_match.group(1)
                http_methods: list[str] = []
                method_routes: list[str] = []
                for attribute, line_no in pending_attributes:
                    http_match = re.match(r"\[(HttpGet|HttpPost|HttpPut|HttpDelete|HttpPatch|HttpHead|HttpOptions)(.*)\]", attribute)
                    if http_match:
                        method_name = http_match.group(1).replace("Http", "").upper()
                        http_methods.append(method_name)
                        route_values = extract_quoted_values(http_match.group(2))
                        method_routes.extend(route_values or [""])
                    elif attribute.startswith("[AcceptVerbs"):
                        verbs = extract_quoted_values(attribute)
                        http_methods.extend([verb.upper() for verb in verbs])
                    elif attribute.startswith("[Route"):
                        method_routes.extend(parse_csharp_route_values(attribute))
                if http_methods or method_routes:
                    for class_route in class_routes:
                        for method_route in unique_preserve(method_routes or [""]):
                            route = join_paths(class_route, method_route)
                            route = route.replace("[controller]", class_name.removesuffix("Controller"))
                            route = route.replace("[action]", handler_name)
                            for method in unique_preserve(http_methods or ["ANY"]):
                                add_record(
                                    records,
                                    source_root,
                                    path,
                                    "aspnet-core",
                                    method,
                                    route,
                                    pending_attributes[0][1],
                                    handler=f"{class_name}.{handler_name}",
                                    controller=class_name,
                                    confidence="high",
                                )
            pending_attributes.clear()
        elif stripped and not stripped.startswith("//"):
            pending_attributes.clear()
        i += 1
    return records


def scan_source_tree(source_dir: Path) -> tuple[list[ApiRecord], int]:
    records: list[ApiRecord] = []
    scanned_files = 0
    for file_path in iter_source_files(source_dir):
        scanned_files += 1
        text = read_text(file_path)
        suffix = file_path.suffix.lower()
        if suffix in {".java", ".kt"}:
            records.extend(parse_spring_file(file_path, source_dir, text))
        elif suffix == ".py":
            records.extend(parse_python_file(file_path, source_dir, text))
        elif suffix in {".js", ".jsx", ".ts", ".tsx"}:
            records.extend(parse_nest_file(file_path, source_dir, text))
            records.extend(parse_express_file(file_path, source_dir, text))
        elif suffix == ".cs":
            records.extend(parse_aspnet_file(file_path, source_dir, text))
    deduped: dict[tuple[str, str, str, str, int], ApiRecord] = {}
    for record in records:
        key = (record.method, record.path, record.framework, record.source_file, record.line)
        deduped[key] = record
    ordered = sorted(
        deduped.values(),
        key=lambda item: (item.path, method_priority(item.method), item.framework, item.source_file, item.line),
    )
    return ordered, scanned_files


def write_json(records: list[ApiRecord], scanned_files: int, source_dir: Path, out_dir: Path) -> Path:
    payload = {
        "source": str(source_dir.resolve()),
        "generated_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "scanned_files": scanned_files,
        "api_count": len(records),
        "framework_counts": dict(Counter(record.framework for record in records)),
        "records": [asdict(record) for record in records],
    }
    output_path = out_dir / "api_inventory.json"
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_path


def write_markdown(records: list[ApiRecord], scanned_files: int, source_dir: Path, out_dir: Path) -> Path:
    framework_counts = Counter(record.framework for record in records)
    lines = [
        "# API Inventory",
        "",
        f"- Source: `{source_dir.resolve()}`",
        f"- Scanned files: `{scanned_files}`",
        f"- API count: `{len(records)}`",
        f"- Generated at: `{datetime.now().astimezone().isoformat(timespec='seconds')}`",
        "",
        "## Framework Summary",
        "",
    ]
    if framework_counts:
        for framework, count in sorted(framework_counts.items()):
            lines.append(f"- `{framework}`: `{count}`")
    else:
        lines.append("- No API definitions were found.")
    lines.extend(["", "## APIs", ""])
    if not records:
        lines.append("No interfaces were extracted from the scanned source tree.")
    else:
        for record in records:
            lines.extend(
                [
                    f"### {record.method} {record.path}",
                    f"- Framework: `{record.framework}`",
                    f"- Handler: `{record.handler or '-'}`",
                    f"- Controller: `{record.controller or '-'}`",
                    f"- Source: `{record.source_file}:{record.line}`",
                    f"- Confidence: `{record.confidence}`",
                    "",
                ]
            )
    output_path = out_dir / "api_inventory.md"
    output_path.write_text("\n".join(lines), encoding="utf-8")
    return output_path


def main() -> int:
    args = parse_args()
    source_dir = Path(args.source).resolve()
    out_dir = Path(args.out).resolve()
    if not source_dir.exists() or not source_dir.is_dir():
        raise SystemExit(f"Source directory does not exist: {source_dir}")
    out_dir.mkdir(parents=True, exist_ok=True)
    records, scanned_files = scan_source_tree(source_dir)
    json_path = write_json(records, scanned_files, source_dir, out_dir)
    markdown_path = write_markdown(records, scanned_files, source_dir, out_dir)
    print(f"scanned_files={scanned_files}")
    print(f"api_count={len(records)}")
    print(f"json={json_path}")
    print(f"markdown={markdown_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
