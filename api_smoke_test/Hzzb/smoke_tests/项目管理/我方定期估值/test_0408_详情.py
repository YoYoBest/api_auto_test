# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：详情
方法：GET
路径：/projValuation/detainfo/${pkId}
来源：src/api/ei-web/externalProj.js:175
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '详情',
 'method': 'GET',
 'path': '/projValuation/detainfo/${pkId}',
 'description': '接口名：详情 | 函数：projValuationDetail | API文件：src/api/ei-web/externalProj.js:175 | '
                '来源组件：src/views/businessView/valuation/components/formPage.vue',
 'function': 'projValuationDetail',
 'api_file': 'src/api/ei-web/externalProj.js:175',
 'component': 'src/views/businessView/valuation/components/formPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2559,
 'destructive': False,
 'body': {}}


def test_get_projvaluation_detainfo_pkid():
    run_smoke(CASE)
