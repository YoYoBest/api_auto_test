# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增基金走访/项目跟踪、资源池走访
方法：POST
路径：/track/add
来源：src/api/mujijin/index.js:341
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增基金走访/项目跟踪、资源池走访',
 'method': 'POST',
 'path': '/track/add',
 'description': '接口名：新增基金走访/项目跟踪、资源池走访 | 函数：trackAdd | API文件：src/api/mujijin/index.js:341 | '
                '来源组件：src/views/ResourcePool/components/trackRecord/components/update.vue',
 'function': 'trackAdd',
 'api_file': 'src/api/mujijin/index.js:341',
 'component': 'src/views/ResourcePool/components/trackRecord/components/update.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1395,
 'destructive': True,
 'body': {}}


def test_post_track_add():
    run_smoke(CASE)
