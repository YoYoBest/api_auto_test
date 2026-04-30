# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取基金分配详情
方法：GET
路径：/allocation/detailAllocation/${id}
来源：src/api/ei-web/projPart.js:1308
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取基金分配详情',
 'method': 'GET',
 'path': '/allocation/detailAllocation/${id}',
 'description': '接口名：获取基金分配详情 | 函数：allocationdetailAllocation | '
                'API文件：src/api/ei-web/projPart.js:1308 | '
                '来源组件：src/views/businessView/fundallocation/index.vue',
 'function': 'allocationdetailAllocation',
 'api_file': 'src/api/ei-web/projPart.js:1308',
 'component': 'src/views/businessView/fundallocation/index.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2611,
 'destructive': False,
 'body': {}}


def test_get_allocation_detailallocation_id():
    run_smoke(CASE)
