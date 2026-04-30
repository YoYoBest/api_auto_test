# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投前项目列表
方法：POST
路径：/back/preProjList
来源：src/api/project/index.js:11
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投前项目列表',
 'method': 'POST',
 'path': '/back/preProjList',
 'description': '接口名：投前项目列表 | 函数：preProjList | API文件：src/api/project/index.js:11 | '
                '来源组件：src/views/businessView/fundallocation/index.vue、src/views/businessView/fundallocation/components/update.vue',
 'function': 'preProjList',
 'api_file': 'src/api/project/index.js:11',
 'component': 'src/views/businessView/fundallocation/index.vue、src/views/businessView/fundallocation/components/update.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2617,
 'destructive': False,
 'body': {}}


def test_post_back_preprojlist():
    run_smoke(CASE)
