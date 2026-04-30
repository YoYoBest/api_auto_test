# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除协议关键条款
方法：DELETE
路径：/contractOther/delete/${id}
来源：src/api/ei-web/inveSituation.js:38
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除协议关键条款',
 'method': 'DELETE',
 'path': '/contractOther/delete/${id}',
 'description': '接口名：删除协议关键条款 | 函数：contractOtherDel | API文件：src/api/ei-web/inveSituation.js:38 | '
                '来源组件：src/views/fundPlat/inveSituation/index.vue',
 'function': 'contractOtherDel',
 'api_file': 'src/api/ei-web/inveSituation.js:38',
 'component': 'src/views/fundPlat/inveSituation/index.vue',
 'tags': ['基金详情', '投资协议执行情况'],
 'source': 'all_api_map.md',
 'doc_line': 1252,
 'destructive': True,
 'body': {}}


def test_delete_contractother_delete_id():
    run_smoke(CASE)
