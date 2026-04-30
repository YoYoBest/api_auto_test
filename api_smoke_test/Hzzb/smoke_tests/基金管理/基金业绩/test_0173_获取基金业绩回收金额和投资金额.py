# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取基金业绩回收金额和投资金额
方法：GET
路径：/performance/init/?fundId=${params.id}&baseDate=${params.baseDate}
来源：src/api/ei-web/fundDetail.js:353
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取基金业绩回收金额和投资金额',
 'method': 'GET',
 'path': '/performance/init/?fundId=${params.id}&baseDate=${params.baseDate}',
 'description': '接口名：获取基金业绩回收金额和投资金额 | 函数：performanceInit | API文件：src/api/ei-web/fundDetail.js:353 '
                '| '
                '来源组件：src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue',
 'function': 'performanceInit',
 'api_file': 'src/api/ei-web/fundDetail.js:353',
 'component': 'src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1080,
 'destructive': False,
 'body': {}}


def test_get_performance_init_fundid_params_id_basedate_params_basedate():
    run_smoke(CASE)
