# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取人员委派数据表详情
方法：GET
路径：/dispatch/detail/${id}
来源：src/api/ei-web/personnelAssignment.js:36
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取人员委派数据表详情',
 'method': 'GET',
 'path': '/dispatch/detail/${id}',
 'description': '接口名：获取人员委派数据表详情 | 函数：dispatchDetail | '
                'API文件：src/api/ei-web/personnelAssignment.js:36 | '
                '来源组件：src/views/fundPlat/personnelAssignment/index.vue、src/views/fundPlat/personnelAssignment/components/update.vue',
 'function': 'dispatchDetail',
 'api_file': 'src/api/ei-web/personnelAssignment.js:36',
 'component': 'src/views/fundPlat/personnelAssignment/index.vue、src/views/fundPlat/personnelAssignment/components/update.vue',
 'tags': ['基金详情', '委派人员管理'],
 'source': 'all_api_map.md',
 'doc_line': 1100,
 'destructive': False,
 'body': {}}


def test_get_dispatch_detail_id():
    run_smoke(CASE)
