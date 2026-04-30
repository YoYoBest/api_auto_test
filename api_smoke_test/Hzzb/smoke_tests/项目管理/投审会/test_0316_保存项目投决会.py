# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：保存项目投决会
方法：POST
路径：/meetingDetail/addProjDecisionMeeting
来源：src/api/ei-web/projPart.js:1167
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '保存项目投决会',
 'method': 'POST',
 'path': '/meetingDetail/addProjDecisionMeeting',
 'description': '接口名：保存项目投决会 | 函数：meetingDetailaddProjDecisionMeeting | '
                'API文件：src/api/ei-web/projPart.js:1167 | '
                '来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue',
 'function': 'meetingDetailaddProjDecisionMeeting',
 'api_file': 'src/api/ei-web/projPart.js:1167',
 'component': 'src/views/projPart/projInveVoteMeeting/components/update.vue',
 'tags': ['投前管理详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 1978,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addprojdecisionmeeting():
    run_smoke(CASE)
