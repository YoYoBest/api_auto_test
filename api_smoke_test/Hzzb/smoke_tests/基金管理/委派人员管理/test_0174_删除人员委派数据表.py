# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除人员委派数据表
方法：DELETE
路径：/dispatch/delete/${id}
来源：src/api/ei-web/personnelAssignment.js:21
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除人员委派数据表',
 'method': 'DELETE',
 'path': '/dispatch/delete/${id}',
 'description': '接口名：删除人员委派数据表 | 函数：dispatchDelete | '
                'API文件：src/api/ei-web/personnelAssignment.js:21 | '
                '来源组件：src/views/fundPlat/personnelAssignment/index.vue',
 'function': 'dispatchDelete',
 'api_file': 'src/api/ei-web/personnelAssignment.js:21',
 'component': 'src/views/fundPlat/personnelAssignment/index.vue',
 'tags': ['基金详情', '委派人员管理'],
 'source': 'all_api_map.md',
 'doc_line': 1088,
 'destructive': True,
 'body': {}}


def test_delete_dispatch_delete_id():
    run_smoke(CASE)
