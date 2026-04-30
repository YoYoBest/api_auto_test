# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：资源池列表导出
方法：POST
路径：/back/resourceListExport
来源：src/api/ei-web/resourcePool.js:77
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '资源池列表导出',
 'method': 'POST',
 'path': '/back/resourceListExport',
 'description': '接口名：资源池列表导出 | 函数：resourceListExport | API文件：src/api/ei-web/resourcePool.js:77 | '
                '来源组件：src/views/ResourcePool/index.vue',
 'function': 'resourceListExport',
 'api_file': 'src/api/ei-web/resourcePool.js:77',
 'component': 'src/views/ResourcePool/index.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1293,
 'destructive': False,
 'body': {}}


def test_post_back_resourcelistexport():
    run_smoke(CASE)
