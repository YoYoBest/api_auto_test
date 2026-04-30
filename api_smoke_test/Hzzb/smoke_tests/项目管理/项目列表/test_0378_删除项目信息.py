# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除项目信息
方法：DELETE
路径：/proj/delete/${params.id}
来源：src/api/project/index.js:110
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除项目信息',
 'method': 'DELETE',
 'path': '/proj/delete/${params.id}',
 'description': '接口名：删除项目信息 | 函数：projDel | API文件：src/api/project/index.js:110 | '
                '来源组件：src/views/projPart/projList/card/index.vue、src/views/businessView/businessInfo/card/card.vue',
 'function': 'projDel',
 'api_file': 'src/api/project/index.js:110',
 'component': 'src/views/projPart/projList/card/index.vue、src/views/businessView/businessInfo/card/card.vue',
 'tags': ['投后管理详情', '项目列表'],
 'source': 'all_api_map.md',
 'doc_line': 2369,
 'destructive': True,
 'body': {}}


def test_delete_proj_delete_params_id():
    run_smoke(CASE)
