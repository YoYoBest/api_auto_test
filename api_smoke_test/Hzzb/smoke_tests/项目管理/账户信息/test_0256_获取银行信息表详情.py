# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取银行信息表详情
方法：GET
路径：/bank/detail/${id}
来源：src/api/ei-web/accountInfo.js:24
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取银行信息表详情',
 'method': 'GET',
 'path': '/bank/detail/${id}',
 'description': '接口名：获取银行信息表详情 | 函数：bankDetail | API文件：src/api/ei-web/accountInfo.js:24 | '
                '来源组件：src/views/fundPlat/AccountInfo/components/dialog.vue',
 'function': 'bankDetail',
 'api_file': 'src/api/ei-web/accountInfo.js:24',
 'component': 'src/views/fundPlat/AccountInfo/components/dialog.vue',
 'tags': ['投前管理详情', '账户信息'],
 'source': 'all_api_map.md',
 'doc_line': 1606,
 'destructive': False,
 'body': {}}


def test_get_bank_detail_id():
    run_smoke(CASE)
