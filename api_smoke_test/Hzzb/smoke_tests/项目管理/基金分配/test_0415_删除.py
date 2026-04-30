# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除
方法：GET
路径：/accountDetail/delete?pkId=${id}
来源：src/api/zijijin/index.js:420
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除',
 'method': 'GET',
 'path': '/accountDetail/delete?pkId=${id}',
 'description': '接口名：删除 | 函数：accountDetailDel | API文件：src/api/zijijin/index.js:420 | '
                '来源组件：src/views/businessView/fundallocation/index.vue',
 'function': 'accountDetailDel',
 'api_file': 'src/api/zijijin/index.js:420',
 'component': 'src/views/businessView/fundallocation/index.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2605,
 'destructive': True,
 'body': {}}


def test_get_accountdetail_delete_pkid_id():
    run_smoke(CASE)
