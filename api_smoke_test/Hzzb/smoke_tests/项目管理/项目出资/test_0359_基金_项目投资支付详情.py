# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金/项目投资支付详情
方法：GET
路径：/payment/detailFund/${id}
来源：src/api/ei-web/projPart.js:99
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金/项目投资支付详情',
 'method': 'GET',
 'path': '/payment/detailFund/${id}',
 'description': '接口名：基金/项目投资支付详情 | 函数：paymentdetailFund | API文件：src/api/ei-web/projPart.js:99 | '
                '来源组件：src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue',
 'function': 'paymentdetailFund',
 'api_file': 'src/api/ei-web/projPart.js:99',
 'component': 'src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2250,
 'destructive': False,
 'body': {}}


def test_get_payment_detailfund_id():
    run_smoke(CASE)
