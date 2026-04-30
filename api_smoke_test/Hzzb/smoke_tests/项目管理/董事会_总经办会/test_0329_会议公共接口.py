# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：会议公共接口
方法：GET
路径：/investMeeting/meetingDetail
来源：src/api/mujijin/index.js:468
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '会议公共接口',
 'method': 'GET',
 'path': '/investMeeting/meetingDetail',
 'description': '接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | '
                '来源组件：src/views/fundPlat/meetingCollection/components/update.vue',
 'function': 'meetingDetail',
 'api_file': 'src/api/mujijin/index.js:468',
 'component': 'src/views/fundPlat/meetingCollection/components/update.vue',
 'tags': ['投前管理详情', '董事会', '总经办会'],
 'source': 'all_api_map.md',
 'doc_line': 2060,
 'destructive': False,
 'body': {}}


def test_get_investmeeting_meetingdetail():
    run_smoke(CASE)
