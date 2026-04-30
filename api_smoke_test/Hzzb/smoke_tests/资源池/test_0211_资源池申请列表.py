# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：资源池申请列表
方法：POST
路径：/proj/applyList
来源：src/api/ei-web/resourcePool.js:122
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '资源池申请列表',
 'method': 'POST',
 'path': '/proj/applyList',
 'description': '接口名：资源池申请列表 | 函数：getResourceList | API文件：src/api/ei-web/resourcePool.js:122 | '
                '来源组件：src/views/ResourcePool/components/ProjectList.vue',
 'function': 'getResourceList',
 'api_file': 'src/api/ei-web/resourcePool.js:122',
 'component': 'src/views/ResourcePool/components/ProjectList.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1323,
 'destructive': False,
 'body': {}}


def test_post_proj_applylist():
    run_smoke(CASE)
