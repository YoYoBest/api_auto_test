# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金投后表决事项
方法：GET
路径：/fund/initAfter
来源：src/api/ei-web/afterVote.js:111
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金投后表决事项',
 'method': 'GET',
 'path': '/fund/initAfter',
 'description': '接口名：基金投后表决事项 | 函数：fundInitAfter | API文件：src/api/ei-web/afterVote.js:111 | '
                '来源组件：src/views/fundPlat/afterVote/voteForm.vue',
 'function': 'fundInitAfter',
 'api_file': 'src/api/ei-web/afterVote.js:111',
 'component': 'src/views/fundPlat/afterVote/voteForm.vue',
 'tags': ['基金详情', '投后表决事项'],
 'source': 'all_api_map.md',
 'doc_line': 1162,
 'destructive': False,
 'body': {}}


def test_get_fund_initafter():
    run_smoke(CASE)
