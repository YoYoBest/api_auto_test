# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：修改基金走访/项目跟踪接口
方法：POST
路径：/track/update
来源：src/api/mujijin/index.js:350
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '修改基金走访/项目跟踪接口',
 'method': 'POST',
 'path': '/track/update',
 'description': '接口名：修改基金走访/项目跟踪接口 | 函数：trackUpdate | API文件：src/api/mujijin/index.js:350 | '
                '来源组件：src/views/businessView/projVisit/components/update.vue',
 'function': 'trackUpdate',
 'api_file': 'src/api/mujijin/index.js:350',
 'component': 'src/views/businessView/projVisit/components/update.vue',
 'tags': ['投后管理详情', '项目走访'],
 'source': 'all_api_map.md',
 'doc_line': 2419,
 'destructive': True,
 'body': {}}


def test_post_track_update():
    run_smoke(CASE)
