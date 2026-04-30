# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：外部项目列表
方法：POST
路径：/proj/outerList
来源：src/api/ei-web/externalProj.js:201
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '外部项目列表',
 'method': 'POST',
 'path': '/proj/outerList',
 'description': '接口名：外部项目列表 | 函数：outerList | API文件：src/api/ei-web/externalProj.js:201 | '
                '来源组件：src/views/fundPlat/attract/index.vue',
 'function': 'outerList',
 'api_file': 'src/api/ei-web/externalProj.js:201',
 'component': 'src/views/fundPlat/attract/index.vue',
 'tags': ['基金详情', '招商引资'],
 'source': 'all_api_map.md',
 'doc_line': 882,
 'destructive': False,
 'body': {}}


def test_post_proj_outerlist():
    run_smoke(CASE)
