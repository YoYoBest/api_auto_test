"""
业务封装类（产投 UAT - UIM 登录相关）：
- rsa：获取 publicKey + requestId
- doLogin：登录

这些字段来自你提供的 Postman Collection：
`loginName / verifyCode / password / requestId`
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .config import Settings
from .crypto import rsa_encrypt_to_base64
from .base_client import ApiResult, BaseApiClient


@dataclass(frozen=True)
class RsaData:
    public_key: str
    request_id: str


class EzgoUimClient:
    def __init__(self, settings: Settings):
        self._settings = settings
        self._http = BaseApiClient(
            base_url=settings.base_url,
            default_headers={
                "Accept": "application/json, text/plain, */*",
                "User-Agent": "python-requests-pytest",
                "X-Tenant-Id": settings.tenant_id,
                "Content-Type": "application/json;charset=UTF-8",
            },
        )

    def rsa(self) -> Tuple[ApiResult, RsaData]:
        r = self._http.post("/rsa", json_body={})
        if not isinstance(r.json, dict):
            data = {}
        else:
            data = r.json.get("data") or {}
        return r, RsaData(public_key=data.get("publicKey", ""), request_id=data.get("requestId", ""))

    def do_login(self, *, login_name: str, password_plain: str, verify_code: str = "") -> ApiResult:
        """
        自动流程：
        1) 调 /rsa 获取公钥 & requestId
        2) 用公钥加密 password
        3) 调 /doLogin
        """
        rsa_resp, rsa_data = self.rsa()
        if rsa_resp.status_code != 200 or not rsa_data.public_key or not rsa_data.request_id:
            raise RuntimeError(
                "调用 /rsa 获取公钥失败，无法继续登录。\n"
                f"HTTP={rsa_resp.status_code}\n"
                f"Body={rsa_resp.text[:200]!r}"
            )
        password_cipher = rsa_encrypt_to_base64(
            rsa_data.public_key,
            password_plain,
            scheme=self._settings.rsa_scheme,
        )

        payload: Dict[str, Any] = {
            "loginName": login_name,
            "verifyCode": verify_code,
            "password": password_cipher,
            "requestId": rsa_data.request_id,
        }
        return self._http.post("/doLogin", json_body=payload)

