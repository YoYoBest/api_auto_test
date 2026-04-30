# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取项目尽调详情
方法：GET
路径：/surveyPlan/detail/${id}
来源：src/api/ei-web/surveyPlan.js:11
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取项目尽调详情',
 'method': 'GET',
 'path': '/surveyPlan/detail/${id}',
 'description': '接口名：获取项目尽调详情 | 函数：detail | API文件：src/api/ei-web/surveyPlan.js:11 | '
                '来源组件：src/views/fundPlat/fundInvestigate/form.vue',
 'function': 'detail',
 'api_file': 'src/api/ei-web/surveyPlan.js:11',
 'component': 'src/views/fundPlat/fundInvestigate/form.vue',
 'tags': ['基金详情', '基金尽调'],
 'source': 'all_api_map.md',
 'doc_line': 228,
 'destructive': False,
 'body': {}}


def test_get_surveyplan_detail_id():
    run_smoke(CASE)
