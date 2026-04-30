# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除基金业绩
方法：DELETE
路径：/performance/delete/${id}
来源：src/api/ei-web/fundDetail.js:346
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除基金业绩',
 'method': 'DELETE',
 'path': '/performance/delete/${id}',
 'description': '接口名：删除基金业绩 | 函数：performanceDelete | API文件：src/api/ei-web/fundDetail.js:346 | '
                '来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue',
 'function': 'performanceDelete',
 'api_file': 'src/api/ei-web/fundDetail.js:346',
 'component': 'src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1050,
 'destructive': True,
 'body': {}}


def test_delete_performance_delete_id():
    run_smoke(CASE)
