# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：导出企业投后管理报告
方法：GET
路径：/afterReport/exportCompanyReport
来源：src/api/ei-web/afterReport.js:62
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '导出企业投后管理报告',
 'method': 'GET',
 'path': '/afterReport/exportCompanyReport',
 'description': '接口名：导出企业投后管理报告 | 函数：afterReportExportCompanyReport | '
                'API文件：src/api/ei-web/afterReport.js:62 | '
                '来源组件：src/views/fundPlat/afterInvestment/index.vue',
 'function': 'afterReportExportCompanyReport',
 'api_file': 'src/api/ei-web/afterReport.js:62',
 'component': 'src/views/fundPlat/afterInvestment/index.vue',
 'tags': ['基金详情', '投后管理报告'],
 'source': 'all_api_map.md',
 'doc_line': 1214,
 'destructive': False,
 'body': {}}


def test_get_afterreport_exportcompanyreport():
    run_smoke(CASE)
