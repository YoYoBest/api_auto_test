# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：外部直投项目列表
方法：POST
路径：/proj/directList
来源：src/api/ei-web/externalProj.js:3
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '外部直投项目列表',
 'method': 'POST',
 'path': '/proj/directList',
 'description': '接口名：外部直投项目列表 | 函数：directList | API文件：src/api/ei-web/externalProj.js:3 | '
                '来源组件：src/views/projPart/reinvestment/components/formPage.vue',
 'function': 'directList',
 'api_file': 'src/api/ei-web/externalProj.js:3',
 'component': 'src/views/projPart/reinvestment/components/formPage.vue',
 'tags': ['基金详情', '返投项目'],
 'source': 'all_api_map.md',
 'doc_line': 962,
 'destructive': False,
 'body': {}}


def test_post_proj_directlist():
    run_smoke(CASE)
