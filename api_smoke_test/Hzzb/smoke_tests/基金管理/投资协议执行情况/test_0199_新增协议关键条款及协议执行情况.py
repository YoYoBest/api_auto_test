# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增协议关键条款及协议执行情况
方法：POST
路径：/contractOther/add
来源：src/api/ei-web/inveSituation.js:21
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增协议关键条款及协议执行情况',
 'method': 'POST',
 'path': '/contractOther/add',
 'description': '接口名：新增协议关键条款及协议执行情况 | 函数：contractOtherAdd | '
                'API文件：src/api/ei-web/inveSituation.js:21 | '
                '来源组件：src/views/fundPlat/inveSituation/index.vue',
 'function': 'contractOtherAdd',
 'api_file': 'src/api/ei-web/inveSituation.js:21',
 'component': 'src/views/fundPlat/inveSituation/index.vue',
 'tags': ['基金详情', '投资协议执行情况'],
 'source': 'all_api_map.md',
 'doc_line': 1246,
 'destructive': True,
 'body': {}}


def test_post_contractother_add():
    run_smoke(CASE)
