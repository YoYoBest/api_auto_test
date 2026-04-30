# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目立项详情
方法：GET
路径：/meetingDetail/projAppDetail/${detailId}
来源：src/api/zijijin/index.js:171
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目立项详情',
 'method': 'GET',
 'path': '/meetingDetail/projAppDetail/${detailId}',
 'description': '接口名：项目立项详情 | 函数：meetingDetailprojMeetingDetail | '
                'API文件：src/api/zijijin/index.js:171 | '
                '来源组件：src/views/projPart/fundestablishment/index.vue、src/views/projPart/fundestablishment/components/update.vue',
 'function': 'meetingDetailprojMeetingDetail',
 'api_file': 'src/api/zijijin/index.js:171',
 'component': 'src/views/projPart/fundestablishment/index.vue、src/views/projPart/fundestablishment/components/update.vue',
 'tags': ['投前管理详情', '项目立项'],
 'source': 'all_api_map.md',
 'doc_line': 1658,
 'destructive': False,
 'body': {}}


def test_get_meetingdetail_projappdetail_detailid():
    run_smoke(CASE)
