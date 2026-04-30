# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：检查出资人是否存在
方法：POST
路径：/contractOther/check
来源：src/api/ei-web/inveSituation.js:51
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '检查出资人是否存在',
 'method': 'POST',
 'path': '/contractOther/check',
 'description': '接口名：检查出资人是否存在 | 函数：contractOtherCheck | API文件：src/api/ei-web/inveSituation.js:51 '
                '| 来源组件：src/views/fundPlat/inveSituation/voteForm.vue',
 'function': 'contractOtherCheck',
 'api_file': 'src/api/ei-web/inveSituation.js:51',
 'component': 'src/views/fundPlat/inveSituation/voteForm.vue',
 'tags': ['基金详情', '投资协议执行情况'],
 'source': 'all_api_map.md',
 'doc_line': 1264,
 'destructive': False,
 'body': {}}


def test_post_contractother_check():
    run_smoke(CASE)
