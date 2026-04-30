# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金业绩列表
方法：POST
路径：/performance/list
来源：src/api/ei-web/fundDetail.js:323
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金业绩列表',
 'method': 'POST',
 'path': '/performance/list',
 'description': '接口名：基金业绩列表 | 函数：performanceList | API文件：src/api/ei-web/fundDetail.js:323 | '
                '来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue',
 'function': 'performanceList',
 'api_file': 'src/api/ei-web/fundDetail.js:323',
 'component': 'src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1044,
 'destructive': False,
 'body': {}}


def test_post_performance_list():
    run_smoke(CASE)
