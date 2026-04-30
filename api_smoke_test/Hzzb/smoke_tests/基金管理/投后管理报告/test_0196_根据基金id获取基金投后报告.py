# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：根据基金id获取基金投后报告
方法：GET
路径：/afterReport/generateFund/${id}
来源：src/api/ei-web/afterReport.js:31
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '根据基金id获取基金投后报告',
 'method': 'GET',
 'path': '/afterReport/generateFund/${id}',
 'description': '接口名：根据基金id获取基金投后报告 | 函数：afterReportGenerateFund | '
                'API文件：src/api/ei-web/afterReport.js:31 | '
                '来源组件：src/views/fundPlat/afterInvestment/voteForm.vue',
 'function': 'afterReportGenerateFund',
 'api_file': 'src/api/ei-web/afterReport.js:31',
 'component': 'src/views/fundPlat/afterInvestment/voteForm.vue',
 'tags': ['基金详情', '投后管理报告'],
 'source': 'all_api_map.md',
 'doc_line': 1226,
 'destructive': False,
 'body': {}}


def test_get_afterreport_generatefund_id_id():
    run_smoke(CASE)
