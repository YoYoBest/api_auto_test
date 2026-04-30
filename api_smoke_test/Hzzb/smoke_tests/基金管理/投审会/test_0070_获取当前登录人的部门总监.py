# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取当前登录人的部门总监
方法：GET
路径：/meetingDetail/getDeptManager
来源：src/api/ei-web/projPart.js:1146
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取当前登录人的部门总监',
 'method': 'GET',
 'path': '/meetingDetail/getDeptManager',
 'description': '接口名：获取当前登录人的部门总监 | 函数：meetingDetailgetDeptManager | '
                'API文件：src/api/ei-web/projPart.js:1146 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue',
 'function': 'meetingDetailgetDeptManager',
 'api_file': 'src/api/ei-web/projPart.js:1146',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/update.vue',
 'tags': ['基金详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 438,
 'destructive': False,
 'body': {}}


def test_get_meetingdetail_getdeptmanager():
    run_smoke(CASE)
