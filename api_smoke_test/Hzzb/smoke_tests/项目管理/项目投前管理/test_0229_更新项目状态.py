# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：更新项目状态
方法：PUT
路径：/proj/updateProjStatus
来源：src/api/project/index.js:239
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '更新项目状态',
 'method': 'PUT',
 'path': '/proj/updateProjStatus',
 'description': '接口名：更新项目状态 | 函数：updateProjStatus | API文件：src/api/project/index.js:239 | '
                '来源组件：src/views/projPart/projList/card/index.vue',
 'function': 'updateProjStatus',
 'api_file': 'src/api/project/index.js:239',
 'component': 'src/views/projPart/projList/card/index.vue',
 'tags': ['ProjectManage', '项目投前管理'],
 'source': 'all_api_map.md',
 'doc_line': 1435,
 'destructive': True,
 'body': {}}


def test_put_proj_updateprojstatus():
    run_smoke(CASE)
