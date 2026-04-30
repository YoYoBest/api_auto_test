"""
从 ``接口信息/杭州资本.postman_collection.json`` 解析「账户信息」下 bank 请求的路径与 body，
避免在测试里写死 JSON。

环境变量 ``POSTMAN_COLLECTION_PATH`` 可覆盖 Collection 文件路径。
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

_FRAMEWORK_ROOT = Path(__file__).resolve().parents[1]

_collection_cache: Optional[dict] = None
_collection_cache_path: Optional[str] = None


def _collection_root() -> dict:
    global _collection_cache, _collection_cache_path
    path = collection_json_path()
    key = str(path.resolve())
    if _collection_cache is None or _collection_cache_path != key:
        _collection_cache = _load_collection()
        _collection_cache_path = key
    return _collection_cache


def _find_collection_under(start: Path) -> Optional[Path]:
    """从 ``start`` 向上查找 ``接口信息/杭州资本.postman_collection.json``。"""
    cur = start.resolve()
    for _ in range(10):
        candidate = cur / "接口信息" / "杭州资本.postman_collection.json"
        if candidate.is_file():
            return candidate
        parent = cur.parent
        if parent == cur:
            break
        cur = parent
    return None


def collection_json_path() -> Path:
    p = os.getenv("POSTMAN_COLLECTION_PATH")
    if p and str(p).strip():
        return Path(p).expanduser().resolve()
    for start in (Path.cwd(), _FRAMEWORK_ROOT):
        found = _find_collection_under(start)
        if found is not None:
            return found
    return _FRAMEWORK_ROOT.parent.parent / "接口信息" / "杭州资本.postman_collection.json"


def _iter_requests(items: Optional[List[dict]]) -> Iterator[dict]:
    for it in items or []:
        if "item" in it:
            yield from _iter_requests(it.get("item"))
        elif "request" in it:
            yield it


def _load_collection() -> dict:
    path = collection_json_path()
    if not path.is_file():
        raise FileNotFoundError(str(path))
    return json.loads(path.read_text(encoding="utf-8"))


def _url_path_parts(req: dict) -> List[str]:
    url = req.get("request", {}).get("url")
    if isinstance(url, dict):
        parts = url.get("path")
        if isinstance(parts, list):
            return [str(p) for p in parts]
    return []


def _method(req: dict) -> str:
    return str(req.get("request", {}).get("method", "")).upper()


def _body_raw_object(req: dict) -> Optional[Dict[str, Any]]:
    body = req.get("request", {}).get("body")
    if not isinstance(body, dict) or body.get("mode") != "raw":
        return None
    raw = body.get("raw")
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        out = json.loads(raw)
    except json.JSONDecodeError:
        return None
    return out if isinstance(out, dict) else None


def _ei_relative_path(parts: List[str]) -> str:
    if not parts or parts[0] != "ezgo":
        return ""
    return "/" + "/".join(parts[1:])


def _detail_delete_template(parts: List[str], segment: str) -> Optional[str]:
    """
    path: ezgo, ei-service, bank, detail|delete, <id>
    → /ei-service/bank/detail/{id}
    """
    if len(parts) < 5 or parts[0] != "ezgo" or parts[-2] != segment:
        return None
    return "/" + "/".join(parts[1:-1]) + "/{id}"


def bank_list_from_collection() -> Tuple[str, Dict[str, Any]]:
    for req in _iter_requests(_collection_root().get("item")):
        if _method(req) != "POST":
            continue
        parts = _url_path_parts(req)
        if len(parts) < 4 or parts[-3:] != ["ei-service", "bank", "list"]:
            continue
        rel = _ei_relative_path(parts)
        body = _body_raw_object(req)
        if rel and body:
            return rel, body
    raise ValueError("Collection 中未找到 POST …/ei-service/bank/list 或 body 非 JSON")


def bank_add_from_collection() -> Tuple[str, Dict[str, Any]]:
    for req in _iter_requests(_collection_root().get("item")):
        if _method(req) != "POST":
            continue
        parts = _url_path_parts(req)
        if len(parts) < 4 or parts[-3:] != ["ei-service", "bank", "add"]:
            continue
        rel = _ei_relative_path(parts)
        body = _body_raw_object(req)
        if rel and body:
            return rel, body
    raise ValueError("Collection 中未找到 POST …/ei-service/bank/add 或 body 非 JSON")


def bank_detail_path_template_from_collection() -> str:
    for req in _iter_requests(_collection_root().get("item")):
        if _method(req) != "GET":
            continue
        parts = _url_path_parts(req)
        tpl = _detail_delete_template(parts, "detail")
        if tpl:
            return tpl
    raise ValueError("Collection 中未找到 GET …/bank/detail/:id")


def bank_delete_path_template_from_collection() -> str:
    for req in _iter_requests(_collection_root().get("item")):
        if _method(req) != "DELETE":
            continue
        parts = _url_path_parts(req)
        tpl = _detail_delete_template(parts, "delete")
        if tpl:
            return tpl
    raise ValueError("Collection 中未找到 DELETE …/bank/delete/:id")
