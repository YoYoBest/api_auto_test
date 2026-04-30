# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目跟踪
方法：POST
路径：/track/synergyProjList
来源：src/api/mujijin/index.js:332
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目跟踪',
 'method': 'POST',
 'path': '/track/synergyProjList',
 'description': '接口名：项目跟踪 | 函数：trackProjList | API文件：src/api/mujijin/index.js:332 | '
                '来源组件：src/views/ResourcePool/components/trackRecord/list.vue',
 'function': 'trackProjList',
 'api_file': 'src/api/mujijin/index.js:332',
 'component': 'src/views/ResourcePool/components/trackRecord/list.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1383,
 'destructive': False,
 'body': {}}


def test_post_track_synergyprojlist():
    run_smoke(CASE)
