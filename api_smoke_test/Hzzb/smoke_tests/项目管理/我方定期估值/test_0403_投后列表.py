# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投后列表
方法：GET
路径：/projValuation/objectValuationList
来源：src/api/ei-web/externalProj.js:132
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投后列表',
 'method': 'GET',
 'path': '/projValuation/objectValuationList',
 'description': '接口名：投后列表 | 函数：objectValuationPage | API文件：src/api/ei-web/externalProj.js:132 | '
                '来源组件：src/views/businessView/valuation/valuationPage.vue',
 'function': 'objectValuationPage',
 'api_file': 'src/api/ei-web/externalProj.js:132',
 'component': 'src/views/businessView/valuation/valuationPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2529,
 'destructive': False,
 'body': {}}


def test_get_projvaluation_objectvaluationlist():
    run_smoke(CASE)
