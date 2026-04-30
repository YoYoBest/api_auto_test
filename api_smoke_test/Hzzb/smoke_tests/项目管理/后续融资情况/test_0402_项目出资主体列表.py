# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目出资主体列表
方法：POST
路径：/proj/funderList
来源：src/api/mujijin/index.js:63
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目出资主体列表',
 'method': 'POST',
 'path': '/proj/funderList',
 'description': '接口名：项目出资主体列表 | 函数：projfunderList | API文件：src/api/mujijin/index.js:63 | '
                '来源组件：src/views/businessView/Subsequentfinancing/components/update.vue',
 'function': 'projfunderList',
 'api_file': 'src/api/mujijin/index.js:63',
 'component': 'src/views/businessView/Subsequentfinancing/components/update.vue',
 'tags': ['投后管理详情', '后续融资情况'],
 'source': 'all_api_map.md',
 'doc_line': 2521,
 'destructive': False,
 'body': {}}


def test_post_proj_funderlist():
    run_smoke(CASE)
