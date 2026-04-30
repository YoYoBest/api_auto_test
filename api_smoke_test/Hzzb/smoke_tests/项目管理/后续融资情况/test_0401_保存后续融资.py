# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：保存后续融资
方法：POST
路径：/followupFinancing/save
来源：src/api/ei-web/projPart.js:1352
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '保存后续融资',
 'method': 'POST',
 'path': '/followupFinancing/save',
 'description': '接口名：保存后续融资 | 函数：followupFinancingsave | API文件：src/api/ei-web/projPart.js:1352 | '
                '来源组件：src/views/businessView/Subsequentfinancing/components/update.vue、src/views/businessView/Subsequentfinancing/components/updatedetail.vue',
 'function': 'followupFinancingsave',
 'api_file': 'src/api/ei-web/projPart.js:1352',
 'component': 'src/views/businessView/Subsequentfinancing/components/update.vue、src/views/businessView/Subsequentfinancing/components/updatedetail.vue',
 'tags': ['投后管理详情', '后续融资情况'],
 'source': 'all_api_map.md',
 'doc_line': 2515,
 'destructive': True,
 'body': {}}


def test_post_followupfinancing_save():
    run_smoke(CASE)
