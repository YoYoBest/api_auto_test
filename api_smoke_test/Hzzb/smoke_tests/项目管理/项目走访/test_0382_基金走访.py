# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金走访
方法：POST
路径：/track/list
来源：src/api/mujijin/index.js:324
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金走访',
 'method': 'POST',
 'path': '/track/list',
 'description': '接口名：基金走访 | 函数：trackList | API文件：src/api/mujijin/index.js:324 | '
                '来源组件：src/views/businessView/projVisit/index.vue',
 'function': 'trackList',
 'api_file': 'src/api/mujijin/index.js:324',
 'component': 'src/views/businessView/projVisit/index.vue',
 'tags': ['投后管理详情', '项目走访'],
 'source': 'all_api_map.md',
 'doc_line': 2395,
 'destructive': False,
 'body': {}}


def test_post_track_list():
    run_smoke(CASE)
