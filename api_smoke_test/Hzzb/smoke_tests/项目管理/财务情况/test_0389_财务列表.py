# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：财务列表
方法：POST
路径：/enteMFina/enteMFinaInfoList
来源：src/api/ei-web/businessView.js:698
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '财务列表',
 'method': 'POST',
 'path': '/enteMFina/enteMFinaInfoList',
 'description': '接口名：财务列表 | 函数：enteMFinaInfoListNew | API文件：src/api/ei-web/businessView.js:698 | '
                '来源组件：src/views/businessView/financeInfo/index.vue',
 'function': 'enteMFinaInfoListNew',
 'api_file': 'src/api/ei-web/businessView.js:698',
 'component': 'src/views/businessView/financeInfo/index.vue',
 'tags': ['投后管理详情', '财务情况'],
 'source': 'all_api_map.md',
 'doc_line': 2439,
 'destructive': False,
 'body': {}}


def test_post_entemfina_entemfinainfolist():
    run_smoke(CASE)
