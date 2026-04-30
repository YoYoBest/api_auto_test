# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除投后管理报告
方法：DELETE
路径：/afterReport/delete/${id}
来源：src/api/ei-web/afterReport.js:72
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除投后管理报告',
 'method': 'DELETE',
 'path': '/afterReport/delete/${id}',
 'description': '接口名：删除投后管理报告 | 函数：afterReportDelete | API文件：src/api/ei-web/afterReport.js:72 | '
                '来源组件：src/views/fundPlat/afterInvestment/index.vue',
 'function': 'afterReportDelete',
 'api_file': 'src/api/ei-web/afterReport.js:72',
 'component': 'src/views/fundPlat/afterInvestment/index.vue',
 'tags': ['基金详情', '投后管理报告'],
 'source': 'all_api_map.md',
 'doc_line': 1220,
 'destructive': True,
 'body': {}}


def test_delete_afterreport_delete_id():
    run_smoke(CASE)
