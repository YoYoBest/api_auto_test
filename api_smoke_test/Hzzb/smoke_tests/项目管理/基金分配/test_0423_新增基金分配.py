# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增基金分配
方法：POST
路径：/allocation/addAllocation
来源：src/api/ei-web/projPart.js:1232
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增基金分配',
 'method': 'POST',
 'path': '/allocation/addAllocation',
 'description': '接口名：新增基金分配 | 函数：allocationaddAllocation | API文件：src/api/ei-web/projPart.js:1232 | '
                '来源组件：src/views/businessView/fundallocation/components/updatedetail.vue',
 'function': 'allocationaddAllocation',
 'api_file': 'src/api/ei-web/projPart.js:1232',
 'component': 'src/views/businessView/fundallocation/components/updatedetail.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2653,
 'destructive': True,
 'body': {}}


def test_post_allocation_addallocation():
    run_smoke(CASE)
