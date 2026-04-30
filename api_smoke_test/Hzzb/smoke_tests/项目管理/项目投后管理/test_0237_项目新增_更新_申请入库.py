# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目新增/更新/申请入库
方法：POST
路径：/proj/addProj
来源：src/api/project/index.js:53
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目新增/更新/申请入库',
 'method': 'POST',
 'path': '/proj/addProj',
 'description': '接口名：项目新增/更新/申请入库 | 函数：projInfoSave | API文件：src/api/project/index.js:53 | '
                '来源组件：src/views/projPart/projList/Modify.vue',
 'function': 'projInfoSave',
 'api_file': 'src/api/project/index.js:53',
 'component': 'src/views/projPart/projList/Modify.vue',
 'tags': ['ProjectManage', '项目投后管理'],
 'source': 'all_api_map.md',
 'doc_line': 1485,
 'destructive': True,
 'body': {}}


def test_post_proj_addproj():
    run_smoke(CASE)
