# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增
方法：POST
路径：/projectdebriefing/add
来源：src/api/ei-web/projPart.js:1844
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增',
 'method': 'POST',
 'path': '/projectdebriefing/add',
 'description': '接口名：新增 | 函数：projProcessAdd | API文件：src/api/ei-web/projPart.js:1844 | '
                '来源组件：src/views/businessView/projProcess/personS.vue',
 'function': 'projProcessAdd',
 'api_file': 'src/api/ei-web/projPart.js:1844',
 'component': 'src/views/businessView/projProcess/personS.vue',
 'tags': ['投后管理详情', '项目进展'],
 'source': 'all_api_map.md',
 'doc_line': 2471,
 'destructive': True,
 'body': {}}


def test_post_projectdebriefing_add():
    run_smoke(CASE)
