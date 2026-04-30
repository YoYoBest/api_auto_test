# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除基金走访/项目跟踪接口
方法：DELETE
路径：/track/delete
来源：src/api/mujijin/index.js:368
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除基金走访/项目跟踪接口',
 'method': 'DELETE',
 'path': '/track/delete',
 'description': '接口名：删除基金走访/项目跟踪接口 | 函数：trackDel | API文件：src/api/mujijin/index.js:368 | '
                '来源组件：src/views/fundPlat/fundVisit/index.vue',
 'function': 'trackDel',
 'api_file': 'src/api/mujijin/index.js:368',
 'component': 'src/views/fundPlat/fundVisit/index.vue',
 'tags': ['基金详情', '基金走访'],
 'source': 'all_api_map.md',
 'doc_line': 122,
 'destructive': True,
 'body': {}}


def test_delete_track_delete():
    run_smoke(CASE)
