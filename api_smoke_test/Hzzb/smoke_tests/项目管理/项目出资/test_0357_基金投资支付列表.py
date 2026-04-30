# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金投资支付列表
方法：POST
路径：/payment/listProj
来源：src/api/zijijin/index.js:191
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金投资支付列表',
 'method': 'POST',
 'path': '/payment/listProj',
 'description': '接口名：基金投资支付列表 | 函数：paymentlistProj | API文件：src/api/zijijin/index.js:191 | '
                '来源组件：src/views/projPart/Contributions/index.vue',
 'function': 'paymentlistProj',
 'api_file': 'src/api/zijijin/index.js:191',
 'component': 'src/views/projPart/Contributions/index.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2238,
 'destructive': False,
 'body': {}}


def test_post_payment_listproj():
    run_smoke(CASE)
