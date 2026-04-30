# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：会议公共接口线新增
方法：POST
路径：/meetingDetail/addAllMeeting
来源：src/api/mujijin/index.js:453
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '会议公共接口线新增',
 'method': 'POST',
 'path': '/meetingDetail/addAllMeeting',
 'description': '接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | '
                '来源组件：src/views/fundPlat/meetingCollection/components/update.vue',
 'function': 'addAllMeeting',
 'api_file': 'src/api/mujijin/index.js:453',
 'component': 'src/views/fundPlat/meetingCollection/components/update.vue',
 'tags': ['投前管理详情', '董事会', '总经办会'],
 'source': 'all_api_map.md',
 'doc_line': 2054,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addallmeeting():
    run_smoke(CASE)
