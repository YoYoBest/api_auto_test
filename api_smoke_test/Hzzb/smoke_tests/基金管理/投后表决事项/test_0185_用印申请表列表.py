# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：用印申请表列表
方法：GET
路径：/fundSeal/page
来源：src/api/ei-web/afterVote.js:104
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '用印申请表列表',
 'method': 'GET',
 'path': '/fundSeal/page',
 'description': '接口名：用印申请表列表 | 函数：fundSealPage | API文件：src/api/ei-web/afterVote.js:104 | '
                '来源组件：src/views/fundPlat/afterVote/voteForm.vue',
 'function': 'fundSealPage',
 'api_file': 'src/api/ei-web/afterVote.js:104',
 'component': 'src/views/fundPlat/afterVote/voteForm.vue',
 'tags': ['基金详情', '投后表决事项'],
 'source': 'all_api_map.md',
 'doc_line': 1156,
 'destructive': False,
 'body': {}}


def test_get_fundseal_page():
    run_smoke(CASE)
