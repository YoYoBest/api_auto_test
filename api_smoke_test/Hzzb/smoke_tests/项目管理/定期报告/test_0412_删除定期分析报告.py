# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除定期分析报告
方法：POST
路径：/epValueRpt/delete/${id}
来源：src/api/ei-web/externalProj.js:195
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除定期分析报告',
 'method': 'POST',
 'path': '/epValueRpt/delete/${id}',
 'description': '接口名：删除定期分析报告 | 函数：deleteEpValuRpt | API文件：src/api/ei-web/externalProj.js:195 | '
                '来源组件：src/views/businessView/report/reportPage.vue',
 'function': 'deleteEpValuRpt',
 'api_file': 'src/api/ei-web/externalProj.js:195',
 'component': 'src/views/businessView/report/reportPage.vue',
 'tags': ['投后管理详情', '定期报告'],
 'source': 'all_api_map.md',
 'doc_line': 2585,
 'destructive': True,
 'body': {}}


def test_post_epvaluerpt_delete_id():
    run_smoke(CASE)
