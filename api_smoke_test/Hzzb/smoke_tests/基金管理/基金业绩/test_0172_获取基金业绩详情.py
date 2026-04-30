# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取基金业绩详情
方法：GET
路径：/performance/detail/${id}
来源：src/api/ei-web/fundDetail.js:339
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取基金业绩详情',
 'method': 'GET',
 'path': '/performance/detail/${id}',
 'description': '接口名：获取基金业绩详情 | 函数：performanceDetail | API文件：src/api/ei-web/fundDetail.js:339 | '
                '来源组件：src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue',
 'function': 'performanceDetail',
 'api_file': 'src/api/ei-web/fundDetail.js:339',
 'component': 'src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1074,
 'destructive': False,
 'body': {}}


def test_get_performance_detail_id():
    run_smoke(CASE)
