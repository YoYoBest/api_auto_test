import pytest
import sys
from pathlib import Path

SMOKE_TESTS_ROOT = Path(__file__).resolve().parent
if str(SMOKE_TESTS_ROOT) not in sys.path:
    sys.path.insert(0, str(SMOKE_TESTS_ROOT))

from src.config import Settings, load_settings


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "bank: 账户信息 ei-service bank 接口冒烟")
from src.base_client import BaseApiClient
from src.uim_client import EzgoUimClient


@pytest.fixture(scope="session")
def settings() -> Settings:
    """全局配置夹具：整个测试会话只加载一次。"""
    return load_settings()


@pytest.fixture(scope="session")
def uim(settings: Settings) -> EzgoUimClient:
    """UIM 业务客户端夹具：封装 rsa + doLogin。"""
    return EzgoUimClient(settings)


@pytest.fixture(scope="session")
def api(settings: Settings) -> BaseApiClient:
    """
    通用请求客户端夹具（直接基于 BaseApiClient）。
    后续写任何接口用例都可以直接用它发请求。
    """
    return BaseApiClient(
        base_url=settings.base_url,
        default_headers={
            "Accept": "application/json, text/plain, */*",
            "User-Agent": "python-requests-pytest",
            "X-Tenant-Id": settings.tenant_id,
            "Content-Type": "application/json;charset=UTF-8",
        },
    )
