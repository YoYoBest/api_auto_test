# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：列表
方法：POST
路径：/afterVote/afterList
来源：src/api/ei-web/afterVote.js:10
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '列表',
 'method': 'POST',
 'path': '/afterVote/afterList',
 'description': '接口名：列表 | 函数：afterList | API文件：src/api/ei-web/afterVote.js:10 | '
                '来源组件：src/views/fundPlat/afterVote/index.vue',
 'function': 'afterList',
 'api_file': 'src/api/ei-web/afterVote.js:10',
 'component': 'src/views/fundPlat/afterVote/index.vue',
 'tags': ['基金详情', '投后表决事项'],
 'source': 'all_api_map.md',
 'doc_line': 1132,
 'destructive': False,
 'body': {}}


def test_post_aftervote_afterlist():
    run_smoke(CASE)
