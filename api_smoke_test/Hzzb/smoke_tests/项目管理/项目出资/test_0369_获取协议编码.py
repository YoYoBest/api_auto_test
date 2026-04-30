# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取协议编码
方法：GET
路径：/contractFile/getCode
来源：src/api/ei-web/projPart.js:888
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取协议编码',
 'method': 'GET',
 'path': '/contractFile/getCode',
 'description': '接口名：获取协议编码 | 函数：contractFilegetCode | API文件：src/api/ei-web/projPart.js:888 | '
                '来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue',
 'function': 'contractFilegetCode',
 'api_file': 'src/api/ei-web/projPart.js:888',
 'component': 'src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2310,
 'destructive': False,
 'body': {}}


def test_get_contractfile_getcode():
    run_smoke(CASE)
