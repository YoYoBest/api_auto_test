# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目保存预审会
方法：POST
路径：/meetingDetail/addProjMeeting
来源：src/api/ei-web/projPart.js:1160
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目保存预审会',
 'method': 'POST',
 'path': '/meetingDetail/addProjMeeting',
 'description': '接口名：项目保存预审会 | 函数：meetingDetailaddProjMeeting | '
                'API文件：src/api/ei-web/projPart.js:1160 | '
                '来源组件：src/views/projPart/projInveMeeting/components/update.vue',
 'function': 'meetingDetailaddProjMeeting',
 'api_file': 'src/api/ei-web/projPart.js:1160',
 'component': 'src/views/projPart/projInveMeeting/components/update.vue',
 'tags': ['投前管理详情', '预审会'],
 'source': 'all_api_map.md',
 'doc_line': 1812,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addprojmeeting():
    run_smoke(CASE)
