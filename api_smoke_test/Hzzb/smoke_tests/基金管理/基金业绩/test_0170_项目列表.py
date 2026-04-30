# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目列表
方法：POST
路径：/proj/list
来源：src/api/project/index.js:4
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目列表',
 'method': 'POST',
 'path': '/proj/list',
 'description': '接口名：项目列表 | 函数：projList | API文件：src/api/project/index.js:4 | '
                '来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue',
 'function': 'projList',
 'api_file': 'src/api/project/index.js:4',
 'component': 'src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue',
 'tags': ['基金详情', '基金业绩'],
 'source': 'all_api_map.md',
 'doc_line': 1062,
 'destructive': False,
 'body': {}}


def test_post_proj_list():
    run_smoke(CASE)
