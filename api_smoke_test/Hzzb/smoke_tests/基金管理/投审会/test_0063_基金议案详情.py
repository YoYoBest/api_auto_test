# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金议案详情
方法：GET
路径：/meetingDetail/fundMeetingDelete?detailId=${id}
来源：src/api/zijijin/index.js:384
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金议案详情',
 'method': 'GET',
 'path': '/meetingDetail/fundMeetingDelete?detailId=${id}',
 'description': '接口名：基金议案详情 | 函数：meetingDetailfundMeetingDelete | '
                'API文件：src/api/zijijin/index.js:384 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/index.vue',
 'function': 'meetingDetailfundMeetingDelete',
 'api_file': 'src/api/zijijin/index.js:384',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/index.vue',
 'tags': ['基金详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 396,
 'destructive': True,
 'body': {}}


def test_get_meetingdetail_fundmeetingdelete_detailid_id():
    run_smoke(CASE)
