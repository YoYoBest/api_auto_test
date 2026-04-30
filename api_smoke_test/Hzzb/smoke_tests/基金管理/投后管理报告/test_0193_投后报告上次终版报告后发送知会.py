# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投后报告上次终版报告后发送知会
方法：GET
路径：/afterReport/sendNotice?id=${id}
来源：src/api/ei-web/afterReport.js:55
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投后报告上次终版报告后发送知会',
 'method': 'GET',
 'path': '/afterReport/sendNotice?id=${id}',
 'description': '接口名：投后报告上次终版报告后发送知会 | 函数：sendNotice | API文件：src/api/ei-web/afterReport.js:55 | '
                '来源组件：src/views/fundPlat/afterInvestment/index.vue',
 'function': 'sendNotice',
 'api_file': 'src/api/ei-web/afterReport.js:55',
 'component': 'src/views/fundPlat/afterInvestment/index.vue',
 'tags': ['基金详情', '投后管理报告'],
 'source': 'all_api_map.md',
 'doc_line': 1208,
 'destructive': False,
 'body': {}}


def test_get_afterreport_sendnotice_id_id():
    run_smoke(CASE)
