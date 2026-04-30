# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金保存投决会
方法：POST
路径：/meetingDetail/addFundDecisionMeeting
来源：src/api/ei-web/projPart.js:1174
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金保存投决会',
 'method': 'POST',
 'path': '/meetingDetail/addFundDecisionMeeting',
 'description': '接口名：基金保存投决会 | 函数：addFundDecisionMeeting | API文件：src/api/ei-web/projPart.js:1174 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue',
 'function': 'addFundDecisionMeeting',
 'api_file': 'src/api/ei-web/projPart.js:1174',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/update.vue',
 'tags': ['基金详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 444,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addfunddecisionmeeting():
    run_smoke(CASE)
