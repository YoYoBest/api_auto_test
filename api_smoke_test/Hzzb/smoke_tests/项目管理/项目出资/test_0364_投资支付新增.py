# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投资支付新增
方法：POST
路径：/payment/addProj
来源：src/api/ei-web/projPart.js:1202
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投资支付新增',
 'method': 'POST',
 'path': '/payment/addProj',
 'description': '接口名：投资支付新增 | 函数：paymentaddProj | API文件：src/api/ei-web/projPart.js:1202 | '
                '来源组件：src/views/projPart/Contributions/components/update.vue',
 'function': 'paymentaddProj',
 'api_file': 'src/api/ei-web/projPart.js:1202',
 'component': 'src/views/projPart/Contributions/components/update.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2280,
 'destructive': True,
 'body': {}}


def test_post_payment_addproj():
    run_smoke(CASE)
