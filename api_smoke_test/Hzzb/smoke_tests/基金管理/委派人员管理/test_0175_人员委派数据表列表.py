# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：人员委派数据表列表
方法：GET
路径：/dispatch/list
来源：src/api/ei-web/personnelAssignment.js:28
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '人员委派数据表列表',
 'method': 'GET',
 'path': '/dispatch/list',
 'description': '接口名：人员委派数据表列表 | 函数：dispatchList | API文件：src/api/ei-web/personnelAssignment.js:28 '
                '| 来源组件：src/views/fundPlat/personnelAssignment/index.vue',
 'function': 'dispatchList',
 'api_file': 'src/api/ei-web/personnelAssignment.js:28',
 'component': 'src/views/fundPlat/personnelAssignment/index.vue',
 'tags': ['基金详情', '委派人员管理'],
 'source': 'all_api_map.md',
 'doc_line': 1094,
 'destructive': False,
 'body': {}}


def test_get_dispatch_list():
    run_smoke(CASE)
