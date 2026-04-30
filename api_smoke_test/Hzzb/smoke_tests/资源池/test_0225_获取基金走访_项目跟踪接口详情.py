# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取基金走访/项目跟踪接口详情
方法：GET
路径：/track/detail
来源：src/api/mujijin/index.js:359
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取基金走访/项目跟踪接口详情',
 'method': 'GET',
 'path': '/track/detail',
 'description': '接口名：获取基金走访/项目跟踪接口详情 | 函数：trackDetail | API文件：src/api/mujijin/index.js:359 | '
                '来源组件：src/views/ResourcePool/components/trackRecord/components/update.vue',
 'function': 'trackDetail',
 'api_file': 'src/api/mujijin/index.js:359',
 'component': 'src/views/ResourcePool/components/trackRecord/components/update.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1407,
 'destructive': False,
 'body': {}}


def test_get_track_detail():
    run_smoke(CASE)
