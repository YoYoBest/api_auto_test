# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：人才引进数据表列表
方法：POST
路径：/person/list
来源：src/api/ei-web/reinvestment.js:75
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '人才引进数据表列表',
 'method': 'POST',
 'path': '/person/list',
 'description': '接口名：人才引进数据表列表 | 函数：personList | API文件：src/api/ei-web/reinvestment.js:75 | '
                '来源组件：src/views/fundPlat/attract/index.vue',
 'function': 'personList',
 'api_file': 'src/api/ei-web/reinvestment.js:75',
 'component': 'src/views/fundPlat/attract/index.vue',
 'tags': ['基金详情', '招商引资'],
 'source': 'all_api_map.md',
 'doc_line': 864,
 'destructive': False,
 'body': {}}


def test_post_person_list():
    run_smoke(CASE)
