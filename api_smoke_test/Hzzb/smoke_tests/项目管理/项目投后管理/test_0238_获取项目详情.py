# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取项目详情
方法：GET
路径：/proj/detail/${id}
来源：src/api/project/index.js:62
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取项目详情',
 'method': 'GET',
 'path': '/proj/detail/${id}',
 'description': '接口名：获取项目详情 | 函数：projInfoDetail | API文件：src/api/project/index.js:62 | '
                '来源组件：src/views/projPart/projList/Modify.vue',
 'function': 'projInfoDetail',
 'api_file': 'src/api/project/index.js:62',
 'component': 'src/views/projPart/projList/Modify.vue',
 'tags': ['ProjectManage', '项目投后管理'],
 'source': 'all_api_map.md',
 'doc_line': 1491,
 'destructive': False,
 'body': {}}


def test_get_proj_detail_id():
    run_smoke(CASE)
