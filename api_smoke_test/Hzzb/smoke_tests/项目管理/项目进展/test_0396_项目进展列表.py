# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目进展列表
方法：POST
路径：/projectProgress/list
来源：src/api/ei-web/businessView.js:44
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目进展列表',
 'method': 'POST',
 'path': '/projectProgress/list',
 'description': '接口名：项目进展列表 | 函数：projectProgressList | API文件：src/api/ei-web/businessView.js:44 | '
                '来源组件：src/views/businessView/activitiesProgress/components/listView.vue',
 'function': 'projectProgressList',
 'api_file': 'src/api/ei-web/businessView.js:44',
 'component': 'src/views/businessView/activitiesProgress/components/listView.vue',
 'tags': ['投后管理详情', '项目进展'],
 'source': 'all_api_map.md',
 'doc_line': 2483,
 'destructive': False,
 'body': {}}


def test_post_projectprogress_list():
    run_smoke(CASE)
