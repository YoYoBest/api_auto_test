# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金业绩图表
方法：POST
路径：/performance/chart
来源：src/api/ei-web/fundDetail.js:360
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金业绩图表',
 'method': 'POST',
 'path': '/performance/chart',
 'description': '接口名：基金业绩图表 | 函数：performanceChart | API文件：src/api/ei-web/fundDetail.js:360 | '
                '来源组件：src/views/fundPlat/fundPerformance/components/lineBar2.vue、src/views/fundPlat/fundPerformance1/components/lineBar2.vue',
 'function': 'performanceChart',
 'api_file': 'src/api/ei-web/fundDetail.js:360',
 'component': 'src/views/fundPlat/fundPerformance/components/lineBar2.vue、src/views/fundPlat/fundPerformance1/components/lineBar2.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1038,
 'destructive': False,
 'body': {}}


def test_post_performance_chart():
    run_smoke(CASE)
