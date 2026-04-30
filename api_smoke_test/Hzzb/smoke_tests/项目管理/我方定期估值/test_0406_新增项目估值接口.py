# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增项目估值接口
方法：POST
路径：/projValuation/add
来源：src/api/ei-web/externalProj.js:161
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增项目估值接口',
 'method': 'POST',
 'path': '/projValuation/add',
 'description': '接口名：新增项目估值接口 | 函数：projValuationAdd | API文件：src/api/ei-web/externalProj.js:161 | '
                '来源组件：src/views/businessView/valuation/components/formPage.vue',
 'function': 'projValuationAdd',
 'api_file': 'src/api/ei-web/externalProj.js:161',
 'component': 'src/views/businessView/valuation/components/formPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2547,
 'destructive': True,
 'body': {}}


def test_post_projvaluation_add():
    run_smoke(CASE)
