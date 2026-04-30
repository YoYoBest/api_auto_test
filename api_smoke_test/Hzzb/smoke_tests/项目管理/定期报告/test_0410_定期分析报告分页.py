# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：定期分析报告分页
方法：GET
路径：/epValueRpt/list
来源：src/api/ei-web/externalProj.js:181
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '定期分析报告分页',
 'method': 'GET',
 'path': '/epValueRpt/list',
 'description': '接口名：定期分析报告分页 | 函数：epValuRptList | API文件：src/api/ei-web/externalProj.js:181 | '
                '来源组件：src/views/businessView/report/reportPage.vue',
 'function': 'epValuRptList',
 'api_file': 'src/api/ei-web/externalProj.js:181',
 'component': 'src/views/businessView/report/reportPage.vue',
 'tags': ['投后管理详情', '定期报告'],
 'source': 'all_api_map.md',
 'doc_line': 2573,
 'destructive': False,
 'body': {}}


def test_get_epvaluerpt_list():
    run_smoke(CASE)
