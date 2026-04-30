# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：内部项目回收款详情
方法：GET
路径：/projValuation/projReceiptQuit/getAfterInitInfo
来源：src/api/ei-web/externalProj.js:154
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '内部项目回收款详情',
 'method': 'GET',
 'path': '/projValuation/projReceiptQuit/getAfterInitInfo',
 'description': '接口名：内部项目回收款详情 | 函数：getAfterInitInfo | API文件：src/api/ei-web/externalProj.js:154 | '
                '来源组件：src/views/businessView/valuation/components/formPage.vue',
 'function': 'getAfterInitInfo',
 'api_file': 'src/api/ei-web/externalProj.js:154',
 'component': 'src/views/businessView/valuation/components/formPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2541,
 'destructive': False,
 'body': {}}


def test_get_projvaluation_projreceiptquit_getafterinitinfo():
    run_smoke(CASE)
