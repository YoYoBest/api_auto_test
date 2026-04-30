"""
基于 requests 的通用请求基类（给 pytest 用例直接调用）。

功能点：
- 统一处理 base_url
- 统一处理默认 headers
- 支持 token 管理（自动注入 Authorization）
- 统一请求日志（method/url/headers/body/响应码/响应体截断）
- 提供 get/post/put/delete 等简洁方法
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests


@dataclass(frozen=True)
class ApiResult:
    """统一返回结构：便于断言/排错。"""

    status_code: int
    text: str
    json: Optional[Dict[str, Any]]
    headers: Dict[str, str]


class BaseApiClient:
    """
    通用 API 请求基类。

    用法示例：
        client = BaseApiClient(base_url="http://xx", default_headers={...})
        client.set_token("xxx")
        r = client.post("/path", json_body={"a": 1})
        assert r.status_code == 200
    """

    def __init__(
        self,
        *,
        base_url: str,
        default_headers: Optional[Dict[str, str]] = None,
        timeout_seconds: int = 30,
        token_header: str = "Authorization",
        token_prefix: str = "Bearer ",
        logger: Optional[logging.Logger] = None,
    ):
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout_seconds
        self._default_headers: Dict[str, str] = dict(default_headers or {})

        self._token_header = token_header
        self._token_prefix = token_prefix
        self._token: Optional[str] = None

        self._session = requests.Session()
        self._log = logger or logging.getLogger(self.__class__.__name__)

    # -------------------------
    # Token management
    # -------------------------
    def set_token(self, token: Optional[str]) -> None:
        """设置 token（None 表示清空）。"""
        self._token = token

    def _build_headers(self, extra_headers: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        headers = dict(self._default_headers)
        if extra_headers:
            headers.update(extra_headers)
        if self._token:
            headers[self._token_header] = f"{self._token_prefix}{self._token}"
        return headers

    # -------------------------
    # Request core
    # -------------------------
    def request(
        self,
        method: str,
        path: str,
        *,
        json_body: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        extra_headers: Optional[Dict[str, str]] = None,
    ) -> ApiResult:
        url = f"{self._base_url}{path}"
        headers = self._build_headers(extra_headers)

        self._log_request(method, url, headers=headers, params=params, json_body=json_body)

        try:
            resp = self._session.request(
                method=method.upper(),
                url=url,
                headers=headers,
                params=params,
                json=json_body,
                timeout=self._timeout,
            )
        except requests.RequestException as e:
            raise RuntimeError(f"HTTP 请求失败：{method} {url}，原因：{e}") from e

        parsed_json: Optional[Dict[str, Any]]
        try:
            parsed_json = resp.json()
        except ValueError:
            parsed_json = None

        result = ApiResult(
            status_code=resp.status_code,
            text=resp.text or "",
            json=parsed_json,
            headers={k: v for k, v in resp.headers.items()},
        )
        self._log_response(method, url, result)
        return result

    # -------------------------
    # Convenience methods
    # -------------------------
    def get(self, path: str, *, params: Optional[Dict[str, Any]] = None, extra_headers: Optional[Dict[str, str]] = None) -> ApiResult:
        return self.request("GET", path, params=params, extra_headers=extra_headers)

    def post(self, path: str, *, json_body: Optional[Dict[str, Any]] = None, extra_headers: Optional[Dict[str, str]] = None) -> ApiResult:
        return self.request("POST", path, json_body=json_body or {}, extra_headers=extra_headers)

    def put(self, path: str, *, json_body: Optional[Dict[str, Any]] = None, extra_headers: Optional[Dict[str, str]] = None) -> ApiResult:
        return self.request("PUT", path, json_body=json_body or {}, extra_headers=extra_headers)

    def delete(
        self, path: str, *, json_body: Optional[Dict[str, Any]] = None, extra_headers: Optional[Dict[str, str]] = None
    ) -> ApiResult:
        return self.request("DELETE", path, json_body=json_body or {}, extra_headers=extra_headers)

    # -------------------------
    # Logging helpers
    # -------------------------
    def _log_request(
        self,
        method: str,
        url: str,
        *,
        headers: Dict[str, str],
        params: Optional[Dict[str, Any]],
        json_body: Optional[Dict[str, Any]],
    ) -> None:
        if not self._log.isEnabledFor(logging.INFO):
            return

        safe_headers = dict(headers)
        if self._token_header in safe_headers:
            safe_headers[self._token_header] = "***"

        msg = {
            "type": "request",
            "method": method.upper(),
            "url": url,
            "headers": safe_headers,
            "params": params or {},
            "json": json_body if json_body is not None else None,
        }
        self._log.info(json.dumps(msg, ensure_ascii=False))

    def _log_response(self, method: str, url: str, result: ApiResult) -> None:
        if not self._log.isEnabledFor(logging.INFO):
            return

        body_preview = result.text[:500]
        msg = {
            "type": "response",
            "method": method.upper(),
            "url": url,
            "status_code": result.status_code,
            "body_preview": body_preview,
        }
        self._log.info(json.dumps(msg, ensure_ascii=False))
