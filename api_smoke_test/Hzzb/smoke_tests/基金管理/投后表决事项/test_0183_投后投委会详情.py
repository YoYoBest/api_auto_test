# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投后投委会详情
方法：GET
路径：/afterVote/fundDetail/${id}
来源：src/api/ei-web/afterVote.js:54
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投后投委会详情',
 'method': 'GET',
 'path': '/afterVote/fundDetail/${id}',
 'description': '接口名：基金-投后投委会详情 | 函数：afterDetail | API文件：src/api/ei-web/afterVote.js:54 | '
                '来源组件：src/views/fundPlat/afterVote/index.vue、src/views/fundPlat/afterVote/voteForm.vue',
 'function': 'afterDetail',
 'api_file': 'src/api/ei-web/afterVote.js:54',
 'component': 'src/views/fundPlat/afterVote/index.vue、src/views/fundPlat/afterVote/voteForm.vue',
 'tags': ['基金详情', '投后表决事项'],
 'source': 'all_api_map.md',
 'doc_line': 1144,
 'destructive': False,
 'body': {}}


def test_get_aftervote_funddetail_id():
    run_smoke(CASE)
