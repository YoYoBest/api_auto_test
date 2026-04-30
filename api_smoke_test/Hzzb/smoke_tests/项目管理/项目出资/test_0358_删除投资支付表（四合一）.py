# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除投资支付表（四合一）
方法：DELETE
路径：/payment/delete/${id}
来源：src/api/zijijin/index.js:390
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除投资支付表（四合一）',
 'method': 'DELETE',
 'path': '/payment/delete/${id}',
 'description': '接口名：删除投资支付表（四合一） | 函数：paymentdelete | API文件：src/api/zijijin/index.js:390 | '
                '来源组件：src/views/projPart/Contributions/index.vue',
 'function': 'paymentdelete',
 'api_file': 'src/api/zijijin/index.js:390',
 'component': 'src/views/projPart/Contributions/index.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2244,
 'destructive': True,
 'body': {}}


def test_delete_payment_delete_id():
    run_smoke(CASE)
