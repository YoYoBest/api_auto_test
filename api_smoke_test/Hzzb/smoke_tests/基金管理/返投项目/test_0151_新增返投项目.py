# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增返投项目
方法：POST
路径：/back/addReturnProj
来源：src/api/ei-web/reinvestment.js:24
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增返投项目',
 'method': 'POST',
 'path': '/back/addReturnProj',
 'description': '接口名：新增返投项目 | 函数：addReturnProj | API文件：src/api/ei-web/reinvestment.js:24 | '
                '来源组件：src/views/projPart/reinvestment/components/formPage.vue',
 'function': 'addReturnProj',
 'api_file': 'src/api/ei-web/reinvestment.js:24',
 'component': 'src/views/projPart/reinvestment/components/formPage.vue',
 'tags': ['基金详情', '返投项目'],
 'source': 'all_api_map.md',
 'doc_line': 944,
 'destructive': True,
 'body': {}}


def test_post_back_addreturnproj():
    run_smoke(CASE)
