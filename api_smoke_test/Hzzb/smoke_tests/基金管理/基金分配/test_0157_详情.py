# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：详情
方法：GET
路径：/accountDetail/totalDetail
来源：src/api/zijijin/index.js:226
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
 'path': '/accountDetail/totalDetail',
 'description': '接口名：详情 | 函数：accountTotal | API文件：src/api/zijijin/index.js:226 | '
                '来源组件：src/views/fundPlat/fundallocation/index.vue',
 'function': 'accountTotal',
 'api_file': 'src/api/zijijin/index.js:226',
 'component': 'src/views/fundPlat/fundallocation/index.vue',
 'tags': ['基金详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 982,
 'destructive': False,
 'body': {}}


def test_get_accountdetail_totaldetail():
    run_smoke(CASE)
