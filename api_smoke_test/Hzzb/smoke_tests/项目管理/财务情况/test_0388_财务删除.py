# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：财务删除
方法：GET
路径：/enteMFina/deleteEnteMFinaInfo?pkId=${pkId}
来源：src/api/ei-web/businessView.js:683
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '财务删除',
 'method': 'GET',
 'path': '/enteMFina/deleteEnteMFinaInfo?pkId=${pkId}',
 'description': '接口名：财务删除 | 函数：deleteEnteMFinaInfoNew | API文件：src/api/ei-web/businessView.js:683 | '
                '来源组件：src/views/businessView/financeInfo/index.vue',
 'function': 'deleteEnteMFinaInfoNew',
 'api_file': 'src/api/ei-web/businessView.js:683',
 'component': 'src/views/businessView/financeInfo/index.vue',
 'tags': ['投后管理详情', '财务情况'],
 'source': 'all_api_map.md',
 'doc_line': 2433,
 'destructive': True,
 'body': {}}


def test_get_entemfina_deleteentemfinainfo_pkid_pkid():
    run_smoke(CASE)
