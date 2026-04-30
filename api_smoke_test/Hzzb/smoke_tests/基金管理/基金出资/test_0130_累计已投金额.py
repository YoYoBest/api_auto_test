# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：累计已投金额
方法：GET
路径：/projDecision/sumInvestAmount
来源：src/api/ei-web/externalProj.js:77
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '累计已投金额',
 'method': 'GET',
 'path': '/projDecision/sumInvestAmount',
 'description': '接口名：累计已投金额 | 函数：sumInvestAmount | API文件：src/api/ei-web/externalProj.js:77 | '
                '来源组件：src/views/projPart/reinvestment/components/formPage.vue',
 'function': 'sumInvestAmount',
 'api_file': 'src/api/ei-web/externalProj.js:77',
 'component': 'src/views/projPart/reinvestment/components/formPage.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 810,
 'destructive': False,
 'body': {}}


def test_get_projdecision_suminvestamount():
    run_smoke(CASE)
