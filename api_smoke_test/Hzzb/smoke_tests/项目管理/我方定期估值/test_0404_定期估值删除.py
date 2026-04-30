# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：定期估值删除
方法：DELETE
路径：/projValuation/delete/${id}
来源：src/api/ei-web/externalProj.js:140
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '定期估值删除',
 'method': 'DELETE',
 'path': '/projValuation/delete/${id}',
 'description': '接口名：定期估值删除 | 函数：projValuationDel | API文件：src/api/ei-web/externalProj.js:140 | '
                '来源组件：src/views/businessView/valuation/valuationPage.vue',
 'function': 'projValuationDel',
 'api_file': 'src/api/ei-web/externalProj.js:140',
 'component': 'src/views/businessView/valuation/valuationPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2535,
 'destructive': True,
 'body': {}}


def test_delete_projvaluation_delete_id():
    run_smoke(CASE)
