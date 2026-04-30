# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金保存预审会
方法：POST
路径：/meetingDetail/addFundMeeting
来源：src/api/ei-web/projPart.js:1153
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金保存预审会',
 'method': 'POST',
 'path': '/meetingDetail/addFundMeeting',
 'description': '接口名：基金保存预审会 | 函数：meetingDetailaddFundMeeting | '
                'API文件：src/api/ei-web/projPart.js:1153 | '
                '来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue',
 'function': 'meetingDetailaddFundMeeting',
 'api_file': 'src/api/ei-web/projPart.js:1153',
 'component': 'src/views/fundPlat/fundInveMeeting/components/update.vue',
 'tags': ['基金详情', '预审会'],
 'source': 'all_api_map.md',
 'doc_line': 302,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addfundmeeting():
    run_smoke(CASE)
