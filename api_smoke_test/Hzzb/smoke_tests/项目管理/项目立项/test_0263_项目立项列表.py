# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目立项列表
方法：POST
路径：/meetingDetail/projAppList
来源：src/api/zijijin/index.js:157
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目立项列表',
 'method': 'POST',
 'path': '/meetingDetail/projAppList',
 'description': '接口名：项目立项列表 | 函数：meetingDetailProjAppList | API文件：src/api/zijijin/index.js:157 | '
                '来源组件：src/views/projPart/fundestablishment/index.vue',
 'function': 'meetingDetailProjAppList',
 'api_file': 'src/api/zijijin/index.js:157',
 'component': 'src/views/projPart/fundestablishment/index.vue',
 'tags': ['投前管理详情', '项目立项'],
 'source': 'all_api_map.md',
 'doc_line': 1652,
 'destructive': False,
 'body': {}}


def test_post_meetingdetail_projapplist():
    run_smoke(CASE)
