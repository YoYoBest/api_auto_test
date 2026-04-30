# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：资源池列表
方法：POST
路径：/back/resourceList
来源：src/api/ei-web/resourcePool.js:148
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '资源池列表',
 'method': 'POST',
 'path': '/back/resourceList',
 'description': '接口名：资源池列表 | 函数：BackListData | API文件：src/api/ei-web/resourcePool.js:148 | '
                '来源组件：src/views/ResourcePool/components/ProjectList.vue',
 'function': 'BackListData',
 'api_file': 'src/api/ei-web/resourcePool.js:148',
 'component': 'src/views/ResourcePool/components/ProjectList.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1329,
 'destructive': False,
 'body': {}}


def test_post_back_resourcelist():
    run_smoke(CASE)
