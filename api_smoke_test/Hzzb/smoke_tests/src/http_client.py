"""
请求封装类（基于 requests.Session）：
- 统一 base_url、headers、超时
- 统一返回：status_code + json
- 统一错误提示：遇到非 JSON 或网络错误时，抛出更清晰的异常
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests


@dataclass(frozen=True)
class HttpResult:
    status_code: int
    text: str
    json: Optional[Dict[str, Any]]


class HttpClient:
    def __init__(
        self,
        *,
        base_url: str,
        default_headers: Optional[Dict[str, str]] = None,
        timeout_seconds: int = 30,
    ):
        self._base_url = base_url.rstrip("/")
        self._default_headers = default_headers or {}
        self._timeout = timeout_seconds
        self._session = requests.Session()

    def request(self, method: str, path: str, *, json_body: Optional[Dict[str, Any]] = None) -> HttpResult:
        url = f"{self._base_url}{path}"
        try:
            r = self._session.request(
                method=method.upper(),
                url=url,
                headers=self._default_headers,
                json=json_body,
                timeout=self._timeout,
            )
        except requests.RequestException as e:
            raise RuntimeError(f"HTTP 请求失败：{method} {url}，原因：{e}") from e

        # 这里不要强制要求一定是 JSON：
        # - 环境偶发 502/网关错误时可能是空 body 或 HTML
        # - 我们仍然把原始 text 保留下来，方便定位
        parsed_json: Optional[Dict[str, Any]]
        try:
            parsed_json = r.json()
        except ValueError:
            parsed_json = None

        return HttpResult(status_code=r.status_code, text=r.text or "", json=parsed_json)

    def get(self, path: str) -> HttpResult:
        return self.request("GET", path, json_body=None)

    def post(self, path: str, json_body: Optional[Dict[str, Any]] = None) -> HttpResult:
        return self.request("POST", path, json_body=json_body or {})

