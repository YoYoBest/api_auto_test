# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增项目立项
方法：POST
路径：/meetingDetail/addProjApp
来源：src/api/zijijin/index.js:164
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增项目立项',
 'method': 'POST',
 'path': '/meetingDetail/addProjApp',
 'description': '接口名：新增项目立项 | 函数：meetingDetailaddProjApp | API文件：src/api/zijijin/index.js:164 | '
                '来源组件：src/views/projPart/fundestablishment/components/update.vue',
 'function': 'meetingDetailaddProjApp',
 'api_file': 'src/api/zijijin/index.js:164',
 'component': 'src/views/projPart/fundestablishment/components/update.vue',
 'tags': ['投前管理详情', '项目立项'],
 'source': 'all_api_map.md',
 'doc_line': 1700,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addprojapp():
    run_smoke(CASE)
