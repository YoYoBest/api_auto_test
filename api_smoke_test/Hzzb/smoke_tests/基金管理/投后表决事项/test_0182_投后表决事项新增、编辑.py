# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投后表决事项新增、编辑
方法：POST
路径：/afterVote/addAfterVote
来源：src/api/ei-web/afterVote.js:25
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投后表决事项新增、编辑',
 'method': 'POST',
 'path': '/afterVote/addAfterVote',
 'description': '接口名：基金-投后表决事项新增、编辑 | 函数：addAfterVote | API文件：src/api/ei-web/afterVote.js:25 | '
                '来源组件：src/views/fundPlat/afterVote/index.vue',
 'function': 'addAfterVote',
 'api_file': 'src/api/ei-web/afterVote.js:25',
 'component': 'src/views/fundPlat/afterVote/index.vue',
 'tags': ['基金详情', '投后表决事项'],
 'source': 'all_api_map.md',
 'doc_line': 1138,
 'destructive': True,
 'body': {}}


def test_post_aftervote_addaftervote():
    run_smoke(CASE)
