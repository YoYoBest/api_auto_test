# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增基金业绩
方法：POST
路径：/performance/add
来源：src/api/ei-web/fundDetail.js:331
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增基金业绩',
 'method': 'POST',
 'path': '/performance/add',
 'description': '接口名：新增基金业绩 | 函数：performanceAdd | API文件：src/api/ei-web/fundDetail.js:331 | '
                '来源组件：src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue',
 'function': 'performanceAdd',
 'api_file': 'src/api/ei-web/fundDetail.js:331',
 'component': 'src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1068,
 'destructive': True,
 'body': {}}


def test_post_performance_add():
    run_smoke(CASE)
