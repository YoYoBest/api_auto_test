# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除信息
方法：GET
路径：/followupFinancing/delete?financingId=${id}
来源：src/api/zijijin/index.js:444
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除信息',
 'method': 'GET',
 'path': '/followupFinancing/delete?financingId=${id}',
 'description': '接口名：删除信息 | 函数：followupFinancingdelete | API文件：src/api/zijijin/index.js:444 | '
                '来源组件：src/views/businessView/Subsequentfinancing/index.vue',
 'function': 'followupFinancingdelete',
 'api_file': 'src/api/zijijin/index.js:444',
 'component': 'src/views/businessView/Subsequentfinancing/index.vue',
 'tags': ['投后管理详情', '后续融资情况'],
 'source': 'all_api_map.md',
 'doc_line': 2497,
 'destructive': True,
 'body': {}}


def test_get_followupfinancing_delete_financingid_id():
    run_smoke(CASE)
