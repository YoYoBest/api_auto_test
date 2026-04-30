# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除会议
方法：DELETE
路径：/meetingDetail/deleteAllMeeting
来源：src/api/mujijin/index.js:461
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除会议',
 'method': 'DELETE',
 'path': '/meetingDetail/deleteAllMeeting',
 'description': '接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | '
                '来源组件：src/views/fundPlat/meetingCollection/index.vue',
 'function': 'deleteAllMeeting',
 'api_file': 'src/api/mujijin/index.js:461',
 'component': 'src/views/fundPlat/meetingCollection/index.vue',
 'tags': ['投前管理详情', '董事会', '总经办会'],
 'source': 'all_api_map.md',
 'doc_line': 2048,
 'destructive': True,
 'body': {}}


def test_delete_meetingdetail_deleteallmeeting():
    run_smoke(CASE)
