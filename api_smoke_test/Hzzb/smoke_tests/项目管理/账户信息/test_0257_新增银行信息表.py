# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增银行信息表
方法：POST
路径：/bank/add
来源：src/api/ei-web/accountInfo.js:31
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增银行信息表',
 'method': 'POST',
 'path': '/bank/add',
 'description': '接口名：新增银行信息表 | 函数：bankAdd | API文件：src/api/ei-web/accountInfo.js:31 | '
                '来源组件：src/views/fundPlat/AccountInfo/components/dialog.vue',
 'function': 'bankAdd',
 'api_file': 'src/api/ei-web/accountInfo.js:31',
 'component': 'src/views/fundPlat/AccountInfo/components/dialog.vue',
 'tags': ['投前管理详情', '账户信息'],
 'source': 'all_api_map.md',
 'doc_line': 1612,
 'destructive': True,
 'body': {}}


def test_post_bank_add():
    run_smoke(CASE)
