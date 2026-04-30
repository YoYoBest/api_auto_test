# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目尽调删除
方法：DELETE
路径：/surveyPlan/delete/${id}
来源：src/api/ei-web/surveyPlan.js:26
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目尽调删除',
 'method': 'DELETE',
 'path': '/surveyPlan/delete/${id}',
 'description': '接口名：项目尽调删除 | 函数：del | API文件：src/api/ei-web/surveyPlan.js:26 | '
                '来源组件：src/views/fundPlat/fundInvestigate/index.vue',
 'function': 'del',
 'api_file': 'src/api/ei-web/surveyPlan.js:26',
 'component': 'src/views/fundPlat/fundInvestigate/index.vue',
 'tags': ['基金详情', '基金尽调'],
 'source': 'all_api_map.md',
 'doc_line': 222,
 'destructive': True,
 'body': {}}


def test_delete_surveyplan_delete_id():
    run_smoke(CASE)
