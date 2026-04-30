#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从接口 Markdown 文档生成 pytest 冒烟测试脚本。

核心规则：
1. 按 Markdown 标题层级生成目录，例如 `# 系统 / ## 模块 / ### 接口`。
2. `###` 标题视为接口条目，标题中的 `【METHOD】` 作为请求方法。
3. 接口条目下方的 `路径：`、`描述：`、`标签：` 会被解析成测试元数据。
4. 生成的测试默认只断言接口未返回 5xx，适合作为“服务可达/路由可用”的冒烟检查。
"""

from __future__ import annotations

import argparse
import json
import os
import pprint
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable


METHOD_RE = re.compile(r"【\s*([A-Z]+)\s*】")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
CODE_VALUE_RE = re.compile(r"`([^`]+)`")
CHINESE_FIELD_RE = re.compile(r"^-\s*([^：:]+)[：:]\s*(.*)$")
PLACEHOLDER_RE = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?")


@dataclass
class Endpoint:
    method: str
    title: str
    path: str = ""
    description: str = ""
    function_name: str = ""
    api_file: str = ""
    component: str = ""
    tags: list[str] = field(default_factory=list)
    source: str = ""
    headings: list[str] = field(default_factory=list)
    line: int = 0

    @property
    def operation_name(self) -> str:
        """从标准标题 `【METHOD】-【模块】-【功能】-操作` 中取最后一段作为操作名。"""
        text = strip_markdown(self.title)
        parts = [part.strip() for part in text.split("-") if part.strip()]
        return parts[-1] if parts else text

    @property
    def destructive(self) -> bool:
        """粗略识别会改数据的接口，默认跳过，避免冒烟时误删或误新增业务数据。"""
        text = f"{self.method} {self.path} {self.operation_name}".lower()
        keywords = (
            "delete",
            "remove",
            "update",
            "modify",
            "save",
            "add",
            "create",
            "del",
            "删除",
            "新增",
            "修改",
            "保存",
            "提交",
            "撤回",
            "审批",
        )
        return self.method in {"DELETE", "PUT", "PATCH"} or any(word in text for word in keywords)


def strip_markdown(value: str) -> str:
    return value.replace("`", "").strip()


def clean_name(value: str, fallback: str = "未命名") -> str:
    """清洗目录名/文件名，保留中文，替换 Windows 不允许的字符。"""
    value = strip_markdown(value)
    value = re.sub(r"^[0-9]+[.、\s]+", "", value)
    value = re.sub(r"[\\/:*?\"<>|]+", "_", value)
    value = re.sub(r"\s+", "_", value).strip("._ ")
    return value or fallback


def snake_name(value: str, fallback: str = "api") -> str:
    """生成稳定的 ASCII 测试函数名片段，中文标题用短 hash 兜底。"""
    ascii_part = re.sub(r"[^A-Za-z0-9]+", "_", value).strip("_").lower()
    if ascii_part:
        return ascii_part[:80]
    return f"{fallback}_{abs(hash(value)) % 100000}"


def extract_code_value(value: str) -> str:
    match = CODE_VALUE_RE.search(value)
    return match.group(1).strip() if match else strip_markdown(value)


def parse_description(value: str) -> dict[str, str]:
    """解析 `描述：接口名：xxx | 函数：foo | API文件：...` 这种管道分隔字段。"""
    result: dict[str, str] = {}
    for part in value.split("|"):
        if "：" in part:
            key, val = part.split("：", 1)
        elif ":" in part:
            key, val = part.split(":", 1)
        else:
            continue
        result[key.strip()] = strip_markdown(val)
    return result


def parse_inline_path(text: str) -> str:
    """兼容 `### 标题 - 路径：`/xx`` 这种路径被拼到标题行里的情况。"""
    if "路径" not in text:
        return ""
    tail = text.split("路径", 1)[1]
    return extract_code_value(tail)


def parse_api_doc(md_path: Path) -> list[Endpoint]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    headings: dict[int, str] = {}
    endpoints: list[Endpoint] = []
    current: Endpoint | None = None

    for index, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        heading_match = HEADING_RE.match(line)
        if heading_match:
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            # 当前标题会覆盖同级及更深层级，用于还原 Markdown 上下级目录关系。
            for old_level in list(headings):
                if old_level >= level:
                    headings.pop(old_level)
            headings[level] = title

            method_match = METHOD_RE.search(title)
            if level >= 3 and method_match:
                current = Endpoint(
                    method=method_match.group(1).upper(),
                    title=title.split("- 路径", 1)[0].strip(),
                    path=parse_inline_path(title),
                    headings=[headings[k] for k in sorted(headings) if k < level],
                    line=index,
                )
                endpoints.append(current)
            else:
                current = None
            continue

        if not current:
            continue

        field_match = CHINESE_FIELD_RE.match(line)
        if not field_match:
            continue

        key = field_match.group(1).strip()
        value = field_match.group(2).strip()
        if key == "路径":
            current.path = extract_code_value(value)
        elif key == "描述":
            current.description = strip_markdown(value)
            desc = parse_description(value)
            current.function_name = desc.get("函数", "")
            current.api_file = desc.get("API文件", "")
            current.component = desc.get("来源组件", "")
        elif key == "标签":
            current.tags = [part.strip() for part in strip_markdown(value).split("/") if part.strip()]
        elif key == "来源":
            current.source = extract_code_value(value)

    return [endpoint for endpoint in endpoints if endpoint.method and endpoint.path]


def normalise_request_path(path: str) -> str:
    """把 `${id}` 这类占位符留给运行时替换，同时补齐开头的 `/`。"""
    path = strip_markdown(path)
    if not path.startswith("/"):
        path = "/" + path
    return path


def build_tree(endpoints: Iterable[Endpoint]) -> dict:
    """按文档标题层级构建 manifest 目录树，便于人工检查上下级关系。"""
    root: dict = {"children": {}, "endpoints": []}
    for endpoint in endpoints:
        node = root
        for heading in endpoint.headings:
            node = node["children"].setdefault(heading, {"children": {}, "endpoints": []})
        node["endpoints"].append(
            {
                "method": endpoint.method,
                "path": endpoint.path,
                "name": endpoint.operation_name,
                "function": endpoint.function_name,
                "api_file": endpoint.api_file,
                "line": endpoint.line,
            }
        )
    return root


def write_common_client(output_dir: Path) -> None:
    (output_dir / "smoke_client.py").write_text(
        '''# -*- coding: utf-8 -*-
"""
pytest 冒烟测试公共客户端。

运行前至少配置：
- 默认被测服务地址：http://111.0.103.101:5443/
- SMOKE_BASE_URL：可选，用于临时覆盖被测服务地址
- SMOKE_TOKEN：可选，Bearer Token
- SMOKE_COOKIE：可选，完整 Cookie 字符串
- SMOKE_ALLOW_MUTATION=1：可选，允许执行新增/修改/删除类接口
"""

from __future__ import annotations

import os
import re
from urllib.parse import urljoin

import pytest
import requests


PLACEHOLDER_RE = re.compile(r"\\$\\{?([A-Za-z_][A-Za-z0-9_]*)\\}?")
DEFAULT_BASE_URL = "http://111.0.103.101:5443/"


def _replace_placeholder(match: re.Match[str]) -> str:
    """从环境变量读取占位符测试值，未配置时用 1 兜底。"""
    name = match.group(1)
    return os.getenv(f"SMOKE_VAR_{name}", os.getenv(name.upper(), "1"))


def render_path(path: str) -> str:
    """替换 `/detail/${id}`、`?fundId=${fundId}` 这类路径变量。"""
    rendered = PLACEHOLDER_RE.sub(_replace_placeholder, path)
    return rendered if rendered.startswith("/") else f"/{rendered}"


def build_headers() -> dict[str, str]:
    headers = {"Accept": "application/json"}
    token = os.getenv("SMOKE_TOKEN")
    cookie = os.getenv("SMOKE_COOKIE")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if cookie:
        headers["Cookie"] = cookie
    return headers


def should_skip_mutation(destructive: bool) -> bool:
    return destructive and os.getenv("SMOKE_ALLOW_MUTATION") != "1"


def run_smoke(case: dict) -> None:
    """执行单个接口冒烟：只检查接口未发生 5xx，业务 4xx 视为服务已响应。"""
    base_url = os.getenv("SMOKE_BASE_URL", DEFAULT_BASE_URL)
    if should_skip_mutation(case.get("destructive", False)):
        pytest.skip("默认跳过可能改数据的接口；如需执行请设置 SMOKE_ALLOW_MUTATION=1")

    method = case["method"].upper()
    url = urljoin(base_url.rstrip("/") + "/", render_path(case["path"]).lstrip("/"))
    timeout = float(os.getenv("SMOKE_TIMEOUT", "15"))
    kwargs = {"headers": build_headers(), "timeout": timeout}
    if method in {"POST", "PUT", "PATCH"}:
        kwargs["json"] = case.get("body", {})

    response = requests.request(method, url, **kwargs)
    assert response.status_code < 500, (
        f"{method} {url} 返回 {response.status_code}: {response.text[:500]}"
    )
''',
        encoding="utf-8",
    )


def test_file_content(endpoint: Endpoint) -> str:
    case = {
        "name": endpoint.operation_name,
        "method": endpoint.method,
        "path": normalise_request_path(endpoint.path),
        "description": endpoint.description,
        "function": endpoint.function_name,
        "api_file": endpoint.api_file,
        "component": endpoint.component,
        "tags": endpoint.tags,
        "source": endpoint.source,
        "doc_line": endpoint.line,
        "destructive": endpoint.destructive,
        "body": {},
    }
    function_name = f"test_{snake_name(endpoint.method)}_{snake_name(endpoint.path + '_' + endpoint.operation_name)}"
    return f'''# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：{endpoint.operation_name}
方法：{endpoint.method}
路径：{normalise_request_path(endpoint.path)}
来源：{endpoint.api_file or "未记录"}
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {pprint.pformat(case, width=100, sort_dicts=False)}


def {function_name}():
    run_smoke(CASE)
'''


def write_tests(endpoints: list[Endpoint], output_dir: Path, clean: bool = False) -> None:
    if clean and output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_common_client(output_dir)

    used_files: set[Path] = set()
    for order, endpoint in enumerate(endpoints, start=1):
        relative_parts = [clean_name(part) for part in endpoint.headings]
        case_dir = output_dir.joinpath(*relative_parts) if relative_parts else output_dir
        case_dir.mkdir(parents=True, exist_ok=True)
        base_name = f"test_{order:04d}_{clean_name(endpoint.operation_name, 'api')}.py"
        target = case_dir / base_name
        while target in used_files or target.exists():
            target = case_dir / f"test_{order:04d}_{clean_name(endpoint.operation_name, 'api')}_{len(used_files)}.py"
        target.write_text(test_file_content(endpoint), encoding="utf-8")
        used_files.add(target)

    manifest = {
        "total": len(endpoints),
        "tree": build_tree(endpoints),
        "endpoints": [
            {
                "method": endpoint.method,
                "path": endpoint.path,
                "name": endpoint.operation_name,
                "headings": endpoint.headings,
                "function": endpoint.function_name,
                "api_file": endpoint.api_file,
                "component": endpoint.component,
                "destructive": endpoint.destructive,
                "line": endpoint.line,
            }
            for endpoint in endpoints
        ],
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (output_dir / "README.md").write_text(
        f"""# 接口冒烟测试

本目录由 `generate_api_smoke_tests.py` 自动生成，共 {len(endpoints)} 个接口。

## 运行

```powershell
$env:SMOKE_BASE_URL="http://111.0.103.101:5443/"
$env:SMOKE_TOKEN="你的 token，可选"
pytest "{output_dir}"
```

默认跳过新增、修改、删除等可能改数据的接口。如需完整执行：

```powershell
$env:SMOKE_ALLOW_MUTATION="1"
pytest "{output_dir}"
```

路径中的 `${{id}}`、`${{fundId}}` 等占位符会优先读取 `SMOKE_VAR_id`、`SMOKE_VAR_fundId`，未配置时使用 `1`。
""",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="从接口 Markdown 生成 pytest 冒烟测试脚本")
    parser.add_argument("--doc", required=True, type=Path, help="接口 Markdown 文档路径")
    parser.add_argument("--output-dir", required=True, type=Path, help="测试脚本输出目录")
    parser.add_argument("--clean", action="store_true", help="生成前清空输出目录")
    args = parser.parse_args()

    endpoints = parse_api_doc(args.doc)
    if not endpoints:
        raise SystemExit(f"未从文档中解析到接口：{args.doc}")

    write_tests(endpoints, args.output_dir, clean=args.clean)
    print(f"已生成 {len(endpoints)} 个接口冒烟测试：{args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
