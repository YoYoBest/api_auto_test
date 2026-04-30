"""
配置模块（新手友好）：

优先级（从高到低）：
1) 环境变量（EZGO_BASE_URL / EZGO_USERNAME / EZGO_TENANT_ID / EZGO_BANK_* ...）
2) .env 文件（可选，python-dotenv 自动加载）
3) Postman 环境文件（可选，通过 POSTMAN_ENV_PATH 指定）

必填：base_url（环境变量 ``EZGO_BASE_URL`` 或 Postman ``base_url``）。
tenant_id 未配置时默认 ``1001``（与 Collection 中账户信息请求头一致）。
bank：服务根址优先 ``EZGO_EI_GATEWAY_BASE_URL`` / Postman ``ezgo_gateway_base``，否则由 ``base_url`` 推导 ``…/ezgo``；路径与业务字段见 Postman ``bank_*`` / ``business_*`` 或对应 ``EZGO_*``。
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

# 本文件位于 .../api_test_framework/src/config.py，保证无论从哪一 cwd 跑 pytest 都能加载项目根下 .env
_FRAMEWORK_ROOT = Path(__file__).resolve().parents[1]


def _read_postman_env_value(env_json_path: str, key: str) -> Optional[str]:
    """
    从 Postman Environment JSON 中读取变量值。
    文件结构示例见：产投UAT环境.postman_environment.json
    """
    try:
        with open(env_json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return None

    for item in data.get("values", []):
        if item.get("enabled") and item.get("key") == key:
            v = item.get("value")
            # Postman 导出的默认空字符串视为“未配置”
            return v if isinstance(v, str) and v.strip() != "" else None
    return None


@dataclass(frozen=True)
class Settings:
    """运行时配置。"""

    base_url: str
    tenant_id: str
    username: Optional[str]
    password: Optional[str]
    password_placeholder: str
    rsa_scheme: str  # pkcs1_v1_5 / oaep
    # 账户信息 bank（路径与业务参数均来自环境变量或 Postman 环境文件，测试内不写死）
    path_bank_list: Optional[str]
    path_bank_add: Optional[str]
    path_bank_detail_template: Optional[str]  # 含占位符 {id}
    path_bank_delete_template: Optional[str]  # 含占位符 {id}
    business_id: Optional[str]
    business_type: Optional[str]
    bank_list_page_size: Optional[str]
    bank_list_curr_page: Optional[str]
    bank_nature: Optional[str]
    bank_status: Optional[str]
    # bank / ei-service 所在网关根（须与 Postman 中访问 …/ezgo/ei-service/… 的前缀一致）
    ei_gateway_base_url: Optional[str]


def _cfg_str(
    env_key: str,
    postman_env_path: str,
    postman_key: str,
) -> Optional[str]:
    """环境变量优先，否则读 Postman 环境 JSON；空串视为未配置。"""
    raw = os.getenv(env_key)
    if raw is not None and str(raw).strip() != "":
        return str(raw).strip()
    v = _read_postman_env_value(postman_env_path, postman_key)
    return v if v and str(v).strip() != "" else None


def load_settings() -> Settings:
    """
    加载配置。
    - 自动加载同目录或当前工作目录下的 `.env`（如果存在）
    - 也支持从 Postman environment JSON 读取默认值
    """

    # 先加载框架目录下的 .env（避免从仓库根目录等非框架 cwd 跑 pytest 时读不到配置）
    load_dotenv(_FRAMEWORK_ROOT / ".env", override=False)
    # 再尝试当前工作目录（便于在子目录放覆盖配置；override=False 已存在的环境变量不被覆盖）
    load_dotenv(override=False)

    postman_env_path = os.getenv(
        "POSTMAN_ENV_PATH",
        str(_FRAMEWORK_ROOT.parent.parent / "接口信息" / "产投UAT环境变量.postman_environment.json"),
    )

    base_url = _cfg_str("EZGO_BASE_URL", postman_env_path, "base_url")
    if not base_url:
        raise ValueError(
            "缺少 base_url：请设置环境变量 EZGO_BASE_URL，或在 Postman 环境文件中配置 base_url。"
        )

    # Postman 精简导出里可能没有 tenant_id，与 Collection 中 X-Tenant-Id: 1001 对齐的兜底
    tenant_id = _cfg_str("EZGO_TENANT_ID", postman_env_path, "tenant_id") or "1001"

    username = _cfg_str("EZGO_USERNAME", postman_env_path, "username")
    password = _cfg_str("EZGO_PASSWORD", postman_env_path, "password")
    password_placeholder = _cfg_str("EZGO_PASSWORD_PLACEHOLDER", postman_env_path, "password_placeholder") or ""

    rsa_scheme = (os.getenv("EZGO_RSA_SCHEME") or "pkcs1_v1_5").strip().lower()

    return Settings(
        base_url=base_url.rstrip("/"),
        tenant_id=tenant_id,
        username=username,
        password=password,
        password_placeholder=password_placeholder,
        rsa_scheme=rsa_scheme,
        path_bank_list=_cfg_str("EZGO_BANK_LIST_PATH", postman_env_path, "bank_list_path"),
        path_bank_add=_cfg_str("EZGO_BANK_ADD_PATH", postman_env_path, "bank_add_path"),
        path_bank_detail_template=_cfg_str(
            "EZGO_BANK_DETAIL_PATH_TEMPLATE", postman_env_path, "bank_detail_path"
        ),
        path_bank_delete_template=_cfg_str(
            "EZGO_BANK_DELETE_PATH_TEMPLATE", postman_env_path, "bank_delete_path"
        ),
        business_id=_cfg_str("EZGO_BUSINESS_ID", postman_env_path, "business_id"),
        business_type=_cfg_str("EZGO_BUSINESS_TYPE", postman_env_path, "business_type"),
        bank_list_page_size=_cfg_str("EZGO_BANK_LIST_PAGE_SIZE", postman_env_path, "bank_list_page_size"),
        bank_list_curr_page=_cfg_str("EZGO_BANK_LIST_CURR_PAGE", postman_env_path, "bank_list_curr_page"),
        bank_nature=_cfg_str("EZGO_BANK_NATURE", postman_env_path, "bank_nature"),
        bank_status=_cfg_str("EZGO_BANK_STATUS", postman_env_path, "bank_status"),
        ei_gateway_base_url=_cfg_str(
            "EZGO_EI_GATEWAY_BASE_URL", postman_env_path, "ezgo_gateway_base"
        ),
    )

