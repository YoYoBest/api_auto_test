# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：会议管理获取详情
方法：GET
路径：/investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}
来源：src/api/ei-web/projPart.js:192
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '会议管理获取详情',
 'method': 'GET',
 'path': '/investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}',
 'description': '接口名：会议管理获取详情 | 函数：investMeetingdetail | API文件：src/api/ei-web/projPart.js:192 | '
                '来源组件：src/views/projPart/projInveMeeting/components/updatedetail.vue、src/views/projPart/projInveMeeting/components/feedback.vue',
 'function': 'investMeetingdetail',
 'api_file': 'src/api/ei-web/projPart.js:192',
 'component': 'src/views/projPart/projInveMeeting/components/updatedetail.vue、src/views/projPart/projInveMeeting/components/feedback.vue',
 'tags': ['投前管理详情', '预审会'],
 'source': 'all_api_map.md',
 'doc_line': 1848,
 'destructive': False,
 'body': {}}


def test_get_investmeeting_detail_detailid_detailid_meetingid_meetingid():
    run_smoke(CASE)
