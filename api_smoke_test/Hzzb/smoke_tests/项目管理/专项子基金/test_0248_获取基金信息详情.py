# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取基金信息详情
方法：GET
路径：/fundInfo/subDetail
来源：src/api/zijijin/index.js:37
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取基金信息详情',
 'method': 'GET',
 'path': '/fundInfo/subDetail',
 'description': '接口名：获取基金信息详情 | 函数：childFundDetail | API文件：src/api/zijijin/index.js:37 | '
                '来源组件：src/views/projPart/childFund/index.vue',
 'function': 'childFundDetail',
 'api_file': 'src/api/zijijin/index.js:37',
 'component': 'src/views/projPart/childFund/index.vue',
 'tags': ['投前管理详情', '专项子基金'],
 'source': 'all_api_map.md',
 'doc_line': 1556,
 'destructive': False,
 'body': {}}


def test_get_fundinfo_subdetail():
    run_smoke(CASE)
