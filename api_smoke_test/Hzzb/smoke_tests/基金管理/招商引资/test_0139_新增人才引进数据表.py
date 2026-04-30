# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增人才引进数据表
方法：POST
路径：/person/add
来源：src/api/ei-web/reinvestment.js:82
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增人才引进数据表',
 'method': 'POST',
 'path': '/person/add',
 'description': '接口名：新增人才引进数据表 | 函数：personAdd | API文件：src/api/ei-web/reinvestment.js:82 | '
                '来源组件：src/views/fundPlat/attract/index.vue',
 'function': 'personAdd',
 'api_file': 'src/api/ei-web/reinvestment.js:82',
 'component': 'src/views/fundPlat/attract/index.vue',
 'tags': ['基金详情', '招商引资'],
 'source': 'all_api_map.md',
 'doc_line': 870,
 'destructive': True,
 'body': {}}


def test_post_person_add():
    run_smoke(CASE)
