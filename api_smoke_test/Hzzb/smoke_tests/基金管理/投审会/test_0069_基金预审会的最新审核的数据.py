# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金预审会的最新审核的数据
方法：GET
路径：/meetingDetail/initMeetingDetail
来源：src/api/ei-web/projPart.js:117
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金预审会的最新审核的数据',
 'method': 'GET',
 'path': '/meetingDetail/initMeetingDetail',
 'description': '接口名：基金预审会的最新审核的数据 | 函数：initMeetingDetail | API文件：src/api/ei-web/projPart.js:117 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue',
 'function': 'initMeetingDetail',
 'api_file': 'src/api/ei-web/projPart.js:117',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/update.vue',
 'tags': ['基金详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 432,
 'destructive': False,
 'body': {}}


def test_get_meetingdetail_initmeetingdetail():
    run_smoke(CASE)
