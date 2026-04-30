# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：招商引资数据概览
方法：GET
路径：/proj/attractOverview
来源：src/api/mujijin/index.js:390
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '招商引资数据概览',
 'method': 'GET',
 'path': '/proj/attractOverview',
 'description': '接口名：招商引资数据概览 | 函数：attractOverview | API文件：src/api/mujijin/index.js:390 | '
                '来源组件：src/views/fundPlat/attractInvestment/index.vue',
 'function': 'attractOverview',
 'api_file': 'src/api/mujijin/index.js:390',
 'component': 'src/views/fundPlat/attractInvestment/index.vue',
 'tags': ['基金详情', '招商引资'],
 'source': 'all_api_map.md',
 'doc_line': 852,
 'destructive': False,
 'body': {}}


def test_get_proj_attractoverview():
    run_smoke(CASE)
