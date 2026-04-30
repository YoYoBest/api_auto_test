# -*- coding: utf-8 -*-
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


PLACEHOLDER_RE = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?")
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
