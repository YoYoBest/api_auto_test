# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：议案删除
方法：DELETE
路径：/meetingDetail/delete/${detailId}
来源：src/api/zijijin/index.js:177
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '议案删除',
 'method': 'DELETE',
 'path': '/meetingDetail/delete/${detailId}',
 'description': '接口名：议案删除 | 函数：meetingDetailprojMeetingDelete | API文件：src/api/zijijin/index.js:177 '
                '| 来源组件：src/views/projPart/fundestablishment/index.vue',
 'function': 'meetingDetailprojMeetingDelete',
 'api_file': 'src/api/zijijin/index.js:177',
 'component': 'src/views/projPart/fundestablishment/index.vue',
 'tags': ['投前管理详情', '项目立项'],
 'source': 'all_api_map.md',
 'doc_line': 1664,
 'destructive': True,
 'body': {}}


def test_delete_meetingdetail_delete_detailid():
    run_smoke(CASE)
