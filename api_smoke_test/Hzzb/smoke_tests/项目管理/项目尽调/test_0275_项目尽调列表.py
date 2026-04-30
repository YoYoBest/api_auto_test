# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目尽调列表
方法：POST
路径：/surveyPlan/list
来源：src/api/ei-web/surveyPlan.js:3
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目尽调列表',
 'method': 'POST',
 'path': '/surveyPlan/list',
 'description': '接口名：项目尽调列表 | 函数：list | API文件：src/api/ei-web/surveyPlan.js:3 | '
                '来源组件：src/views/projPart/investigate/index.vue',
 'function': 'list',
 'api_file': 'src/api/ei-web/surveyPlan.js:3',
 'component': 'src/views/projPart/investigate/index.vue',
 'tags': ['投前管理详情', '项目尽调'],
 'source': 'all_api_map.md',
 'doc_line': 1726,
 'destructive': False,
 'body': {}}


def test_post_surveyplan_list():
    run_smoke(CASE)
