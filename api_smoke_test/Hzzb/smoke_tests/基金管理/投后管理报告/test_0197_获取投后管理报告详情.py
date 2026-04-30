# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取投后管理报告详情
方法：GET
路径：/afterReport/detail/${id}
来源：src/api/ei-web/afterReport.js:39
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取投后管理报告详情',
 'method': 'GET',
 'path': '/afterReport/detail/${id}',
 'description': '接口名：获取投后管理报告详情 | 函数：afterReportDetail | API文件：src/api/ei-web/afterReport.js:39 | '
                '来源组件：src/views/fundPlat/afterInvestment/voteForm.vue',
 'function': 'afterReportDetail',
 'api_file': 'src/api/ei-web/afterReport.js:39',
 'component': 'src/views/fundPlat/afterInvestment/voteForm.vue',
 'tags': ['基金详情', '投后管理报告'],
 'source': 'all_api_map.md',
 'doc_line': 1232,
 'destructive': False,
 'body': {}}


def test_get_afterreport_detail_id():
    run_smoke(CASE)
