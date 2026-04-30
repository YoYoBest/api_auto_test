# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增人员委派数据表
方法：POST
路径：/dispatch/add
来源：src/api/ei-web/personnelAssignment.js:4
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增人员委派数据表',
 'method': 'POST',
 'path': '/dispatch/add',
 'description': '接口名：新增人员委派数据表 | 函数：dispatchAdd | API文件：src/api/ei-web/personnelAssignment.js:4 | '
                '来源组件：src/views/fundPlat/personnelAssignment/components/update.vue',
 'function': 'dispatchAdd',
 'api_file': 'src/api/ei-web/personnelAssignment.js:4',
 'component': 'src/views/fundPlat/personnelAssignment/components/update.vue',
 'tags': ['基金详情', '委派人员管理'],
 'source': 'all_api_map.md',
 'doc_line': 1118,
 'destructive': True,
 'body': {}}


def test_post_dispatch_add():
    run_smoke(CASE)
