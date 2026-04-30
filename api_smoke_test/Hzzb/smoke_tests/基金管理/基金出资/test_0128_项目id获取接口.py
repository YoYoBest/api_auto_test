# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目id获取接口
方法：GET
路径：/proj/getUID
来源：src/api/ei-web/reinvestment.js:95
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目id获取接口',
 'method': 'GET',
 'path': '/proj/getUID',
 'description': '接口名：项目id获取接口 | 函数：getUID | API文件：src/api/ei-web/reinvestment.js:95 | '
                '来源组件：src/views/projPart/reinvestment/components/formPage.vue',
 'function': 'getUID',
 'api_file': 'src/api/ei-web/reinvestment.js:95',
 'component': 'src/views/projPart/reinvestment/components/formPage.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 798,
 'destructive': False,
 'body': {}}


def test_get_proj_getuid_id():
    run_smoke(CASE)
