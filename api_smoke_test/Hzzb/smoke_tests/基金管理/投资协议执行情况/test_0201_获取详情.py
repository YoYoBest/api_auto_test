# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取详情
方法：GET
路径：/contractOther/detail/${id}
来源：src/api/ei-web/inveSituation.js:44
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取详情',
 'method': 'GET',
 'path': '/contractOther/detail/${id}',
 'description': '接口名：获取详情 | 函数：contractOtherDetail | API文件：src/api/ei-web/inveSituation.js:44 | '
                '来源组件：src/views/fundPlat/inveSituation/voteForm.vue',
 'function': 'contractOtherDetail',
 'api_file': 'src/api/ei-web/inveSituation.js:44',
 'component': 'src/views/fundPlat/inveSituation/voteForm.vue',
 'tags': ['基金详情', '投资协议执行情况'],
 'source': 'all_api_map.md',
 'doc_line': 1258,
 'destructive': False,
 'body': {}}


def test_get_contractother_detail_id():
    run_smoke(CASE)
