# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：协议关键条款及协议执行情况列表
方法：GET
路径：/contractOther/list
来源：src/api/ei-web/inveSituation.js:4
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '协议关键条款及协议执行情况列表',
 'method': 'GET',
 'path': '/contractOther/list',
 'description': '接口名：协议关键条款及协议执行情况列表 | 函数：contractOtherList | '
                'API文件：src/api/ei-web/inveSituation.js:4 | '
                '来源组件：src/views/fundPlat/inveSituation/index.vue',
 'function': 'contractOtherList',
 'api_file': 'src/api/ei-web/inveSituation.js:4',
 'component': 'src/views/fundPlat/inveSituation/index.vue',
 'tags': ['基金详情', '投资协议执行情况'],
 'source': 'all_api_map.md',
 'doc_line': 1240,
 'destructive': False,
 'body': {}}


def test_get_contractother_list():
    run_smoke(CASE)
