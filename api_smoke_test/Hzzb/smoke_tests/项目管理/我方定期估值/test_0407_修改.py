# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：修改
方法：POST
路径：/projValuation/update/${pkId}
来源：src/api/ei-web/externalProj.js:168
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '修改',
 'method': 'POST',
 'path': '/projValuation/update/${pkId}',
 'description': '接口名：修改 | 函数：projValuationUpdate | API文件：src/api/ei-web/externalProj.js:168 | '
                '来源组件：src/views/businessView/valuation/components/formPage.vue',
 'function': 'projValuationUpdate',
 'api_file': 'src/api/ei-web/externalProj.js:168',
 'component': 'src/views/businessView/valuation/components/formPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2553,
 'destructive': True,
 'body': {}}


def test_post_projvaluation_update_pkid():
    run_smoke(CASE)
