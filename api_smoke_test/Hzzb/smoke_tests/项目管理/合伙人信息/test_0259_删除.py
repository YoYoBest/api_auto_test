# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除
方法：DELETE
路径：/inveDetail/delete/${id}
来源：src/api/zijijin/index.js:426
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除',
 'method': 'DELETE',
 'path': '/inveDetail/delete/${id}',
 'description': '接口名：删除 | 函数：inveDetaildelete | API文件：src/api/zijijin/index.js:426 | '
                '来源组件：src/views/fundPlat/InvestorInformation/index.vue',
 'function': 'inveDetaildelete',
 'api_file': 'src/api/zijijin/index.js:426',
 'component': 'src/views/fundPlat/InvestorInformation/index.vue',
 'tags': ['投前管理详情', '合伙人信息'],
 'source': 'all_api_map.md',
 'doc_line': 1626,
 'destructive': True,
 'body': {}}


def test_delete_invedetail_delete_id():
    run_smoke(CASE)
