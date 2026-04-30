# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：会议结果录入详情
方法：GET
路径：/result/detailInfo
来源：src/api/ei-web/projPart.js:244
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '会议结果录入详情',
 'method': 'GET',
 'path': '/result/detailInfo',
 'description': '接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 '
                '| 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue',
 'function': 'resultDetail',
 'api_file': 'src/api/ei-web/projPart.js:244',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue',
 'tags': ['投前管理详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 1996,
 'destructive': False,
 'body': {}}


def test_get_result_detailinfo():
    run_smoke(CASE)
