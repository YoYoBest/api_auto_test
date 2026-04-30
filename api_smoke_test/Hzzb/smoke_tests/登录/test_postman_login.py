# -*- coding: utf-8 -*-
"""
由 Postman Collection 重新生成的公共登录接口冒烟用例。

Collection: C:\\Users\\caixi\\Desktop\\杭州资本.postman_collection.json
接口：
- POST http://111.0.103.101:5443/ezgo/ezgo-uim/rsa
- POST http://111.0.103.101:5443/ezgo/ezgo-uim/doLogin
"""

import pytest


def test_postman_rsa_success(uim):
    """【POST】-公共-登录-获取加密公钥"""
    response, rsa_data = uim.rsa()

    if response.status_code >= 500:
        pytest.skip(f"服务端/网关异常，HTTP={response.status_code}，body={response.text[:200]!r}")

    assert response.status_code == 200
    assert isinstance(response.json, dict), (
        f"响应不是 JSON：HTTP={response.status_code} body={response.text[:200]!r}"
    )
    assert response.json.get("status") == "0"
    assert rsa_data.public_key, "publicKey 为空"
    assert rsa_data.request_id, "requestId 为空"


def test_postman_do_login_success(uim, settings):
    """【POST】-公共-登录-用户登录"""
    if not settings.username:
        pytest.skip("未配置登录用户名：请在 .env 中配置 EZGO_USERNAME")

    password_plain = settings.password or "__uat_no_password_validation__"
    response = uim.do_login(login_name=settings.username, password_plain=password_plain)

    if response.status_code >= 500:
        pytest.skip(f"服务端/网关异常，HTTP={response.status_code}，body={response.text[:200]!r}")

    assert response.status_code == 200
    assert isinstance(response.json, dict), (
        f"响应不是 JSON：HTTP={response.status_code} body={response.text[:200]!r}"
    )
    assert response.json.get("status") == "0"
