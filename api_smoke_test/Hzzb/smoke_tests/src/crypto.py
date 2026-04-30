"""
RSA 加密工具（与 Postman Collection 中的 doLogin 密文格式对齐）：
- 输入：/rsa 返回的 publicKey（Base64 DER 格式） + 明文密码
- 输出：Base64 密文字符串（可直接放到 doLogin 的 password 字段）
"""

from __future__ import annotations

import base64

from Crypto.Cipher import PKCS1_OAEP, PKCS1_v1_5
from Crypto.PublicKey import RSA


def rsa_encrypt_to_base64(public_key_b64: str, plaintext: str, *, scheme: str) -> str:
    """
    :param public_key_b64: /rsa 返回的 data.publicKey（Base64 DER）
    :param plaintext: 明文（例如登录密码）
    :param scheme: pkcs1_v1_5 或 oaep
    :return: Base64 密文
    """

    key_der = base64.b64decode(public_key_b64)
    pub_key = RSA.import_key(key_der)
    data = plaintext.encode("utf-8")

    if scheme == "pkcs1_v1_5":
        cipher = PKCS1_v1_5.new(pub_key)
        ct = cipher.encrypt(data)
    elif scheme == "oaep":
        cipher = PKCS1_OAEP.new(pub_key)
        ct = cipher.encrypt(data)
    else:
        raise ValueError(f"不支持的 RSA scheme：{scheme}（仅支持 pkcs1_v1_5 / oaep）")

    return base64.b64encode(ct).decode("ascii")

