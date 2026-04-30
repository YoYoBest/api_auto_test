# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：详情
方法：GET
路径：/accountDetail/afterTotalDetail
来源：src/api/zijijin/index.js:234
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '详情',
 'method': 'GET',
 'path': '/accountDetail/afterTotalDetail',
 'description': '接口名：详情 | 函数：afterTotalDetail | API文件：src/api/zijijin/index.js:234 | '
                '来源组件：src/views/businessView/fundallocation/index.vue',
 'function': 'afterTotalDetail',
 'api_file': 'src/api/zijijin/index.js:234',
 'component': 'src/views/businessView/fundallocation/index.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2599,
 'destructive': False,
 'body': {}}


def test_get_accountdetail_aftertotaldetail():
    run_smoke(CASE)
