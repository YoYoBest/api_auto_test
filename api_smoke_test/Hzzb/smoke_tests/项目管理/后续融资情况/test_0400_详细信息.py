# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：详细信息
方法：GET
路径：/followupFinancing/detail/${id}
来源：src/api/ei-web/projPart.js:1302
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '详细信息',
 'method': 'GET',
 'path': '/followupFinancing/detail/${id}',
 'description': '接口名：详细信息 | 函数：followupFinancingdetail | API文件：src/api/ei-web/projPart.js:1302 | '
                '来源组件：src/views/businessView/Subsequentfinancing/components/update.vue、src/views/businessView/Subsequentfinancing/components/updatedetail.vue',
 'function': 'followupFinancingdetail',
 'api_file': 'src/api/ei-web/projPart.js:1302',
 'component': 'src/views/businessView/Subsequentfinancing/components/update.vue、src/views/businessView/Subsequentfinancing/components/updatedetail.vue',
 'tags': ['投后管理详情', '后续融资情况'],
 'source': 'all_api_map.md',
 'doc_line': 2509,
 'destructive': False,
 'body': {}}


def test_get_followupfinancing_detail_id():
    run_smoke(CASE)
