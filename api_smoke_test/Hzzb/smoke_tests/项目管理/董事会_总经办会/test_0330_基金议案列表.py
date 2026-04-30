# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金议案列表
方法：POST
路径：/meetingDetail/fundMeetingList
来源：src/api/zijijin/index.js:128
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金议案列表',
 'method': 'POST',
 'path': '/meetingDetail/fundMeetingList',
 'description': '接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 '
                '| 来源组件：src/views/fundPlat/meetingCollection/components/update.vue',
 'function': 'meetingDetailfundMeetingList',
 'api_file': 'src/api/zijijin/index.js:128',
 'component': 'src/views/fundPlat/meetingCollection/components/update.vue',
 'tags': ['投前管理详情', '董事会', '总经办会'],
 'source': 'all_api_map.md',
 'doc_line': 2066,
 'destructive': False,
 'body': {}}


def test_post_meetingdetail_fundmeetinglist():
    run_smoke(CASE)
