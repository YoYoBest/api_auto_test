# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：返投认定项目列表
方法：GET
路径：/back/returnProjFillList
来源：src/api/ei-web/taskFill.js:49
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '返投认定项目列表',
 'method': 'GET',
 'path': '/back/returnProjFillList',
 'description': '接口名：返投认定项目列表 | 函数：returnProjFillList | API文件：src/api/ei-web/taskFill.js:49 | '
                '来源组件：src/views/fundPlat/reinvestProj/update.vue',
 'function': 'returnProjFillList',
 'api_file': 'src/api/ei-web/taskFill.js:49',
 'component': 'src/views/fundPlat/reinvestProj/update.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 756,
 'destructive': False,
 'body': {}}


def test_get_back_returnprojfilllist():
    run_smoke(CASE)
