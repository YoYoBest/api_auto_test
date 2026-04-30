# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：财务详情
方法：GET
路径：/enteMFina/fundEnteMFinaInfo/detail/${pkId}
来源：src/api/ei-web/businessView.js:676
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '财务详情',
 'method': 'GET',
 'path': '/enteMFina/fundEnteMFinaInfo/detail/${pkId}',
 'description': '接口名：财务详情 | 函数：fundEnteMFinaInfoDetailNew | '
                'API文件：src/api/ei-web/businessView.js:676 | '
                '来源组件：src/views/businessView/financeInfo/components/formPage.vue',
 'function': 'fundEnteMFinaInfoDetailNew',
 'api_file': 'src/api/ei-web/businessView.js:676',
 'component': 'src/views/businessView/financeInfo/components/formPage.vue',
 'tags': ['投后管理详情', '财务情况'],
 'source': 'all_api_map.md',
 'doc_line': 2457,
 'destructive': False,
 'body': {}}


def test_get_entemfina_fundentemfinainfo_detail_pkid():
    run_smoke(CASE)
