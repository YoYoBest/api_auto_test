# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：保存定期分析报告
方法：POST
路径：/epValueRpt/add
来源：src/api/ei-web/externalProj.js:188
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '保存定期分析报告',
 'method': 'POST',
 'path': '/epValueRpt/add',
 'description': '接口名：保存定期分析报告 | 函数：saveEpValuRptInfo | API文件：src/api/ei-web/externalProj.js:188 | '
                '来源组件：src/views/businessView/report/reportPage.vue',
 'function': 'saveEpValuRptInfo',
 'api_file': 'src/api/ei-web/externalProj.js:188',
 'component': 'src/views/businessView/report/reportPage.vue',
 'tags': ['投后管理详情', '定期报告'],
 'source': 'all_api_map.md',
 'doc_line': 2579,
 'destructive': True,
 'body': {}}


def test_post_epvaluerpt_add():
    run_smoke(CASE)
