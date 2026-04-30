# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：列表
方法：POST
路径：/inveDetail/list
来源：src/api/zijijin/index.js:242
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
 'path': '/inveDetail/list',
 'description': '接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue、src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue',
 'function': 'inveDetaillist',
 'api_file': 'src/api/zijijin/index.js:242',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/update.vue、src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue',
 'tags': ['基金详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 426,
 'destructive': False,
 'body': {}}


def test_post_invedetail_list():
    run_smoke(CASE)
