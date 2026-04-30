# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：财务新增
方法：POST
路径：/enteMFina/addEnteMFinaInfo
来源：src/api/ei-web/businessView.js:660
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '财务新增',
 'method': 'POST',
 'path': '/enteMFina/addEnteMFinaInfo',
 'description': '接口名：财务新增 | 函数：addEnteMFinaInfoNew | API文件：src/api/ei-web/businessView.js:660 | '
                '来源组件：src/views/businessView/financeInfo/components/formPage.vue',
 'function': 'addEnteMFinaInfoNew',
 'api_file': 'src/api/ei-web/businessView.js:660',
 'component': 'src/views/businessView/financeInfo/components/formPage.vue',
 'tags': ['投后管理详情', '财务情况'],
 'source': 'all_api_map.md',
 'doc_line': 2445,
 'destructive': True,
 'body': {}}


def test_post_entemfina_addentemfinainfo():
    run_smoke(CASE)
