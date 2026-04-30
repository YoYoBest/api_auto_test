# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：出资初始化数据
方法：GET
路径：/payment/contractInitDetail
来源：src/api/ei-web/projPart.js:1209
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '出资初始化数据',
 'method': 'GET',
 'path': '/payment/contractInitDetail',
 'description': '接口名：新增基金详情-出资初始化数据 | 函数：contractInitDetail | '
                'API文件：src/api/ei-web/projPart.js:1209 | '
                '来源组件：src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue',
 'function': 'contractInitDetail',
 'api_file': 'src/api/ei-web/projPart.js:1209',
 'component': 'src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2256,
 'destructive': False,
 'body': {}}


def test_get_payment_contractinitdetail():
    run_smoke(CASE)
