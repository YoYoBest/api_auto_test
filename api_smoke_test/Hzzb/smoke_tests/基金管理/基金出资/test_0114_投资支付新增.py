# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投资支付新增
方法：POST
路径：/payment/addFund
来源：src/api/ei-web/projPart.js:1195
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
 'path': '/payment/addFund',
 'description': '接口名：投资支付新增 | 函数：paymentaddFund | API文件：src/api/ei-web/projPart.js:1195 | '
                '来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue',
 'function': 'paymentaddFund',
 'api_file': 'src/api/ei-web/projPart.js:1195',
 'component': 'src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 714,
 'destructive': True,
 'body': {}}


def test_post_payment_addfund():
    run_smoke(CASE)
