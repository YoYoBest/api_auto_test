# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取后续融资列表
方法：POST
路径：/followupFinancing/followupFinancingList
来源：src/api/zijijin/index.js:284
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取后续融资列表',
 'method': 'POST',
 'path': '/followupFinancing/followupFinancingList',
 'description': '接口名：获取后续融资列表 | 函数：followupFinancingfollowupFinancingList | '
                'API文件：src/api/zijijin/index.js:284 | '
                '来源组件：src/views/businessView/valuation/components/formPage.vue',
 'function': 'followupFinancingfollowupFinancingList',
 'api_file': 'src/api/zijijin/index.js:284',
 'component': 'src/views/businessView/valuation/components/formPage.vue',
 'tags': ['投后管理详情', '我方定期估值'],
 'source': 'all_api_map.md',
 'doc_line': 2565,
 'destructive': False,
 'body': {}}


def test_post_followupfinancing_followupfinancinglist():
    run_smoke(CASE)
