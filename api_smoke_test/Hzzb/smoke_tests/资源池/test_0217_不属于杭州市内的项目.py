# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：不属于杭州市内的项目
方法：POST
路径：/proj/notInHZList
来源：src/api/ei-web/externalProj.js:10
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '不属于杭州市内的项目',
 'method': 'POST',
 'path': '/proj/notInHZList',
 'description': '接口名：不属于杭州市内的项目 | 函数：notInHZList | API文件：src/api/ei-web/externalProj.js:10 | '
                '来源组件：src/views/ResourcePool/components/FormPage.vue',
 'function': 'notInHZList',
 'api_file': 'src/api/ei-web/externalProj.js:10',
 'component': 'src/views/ResourcePool/components/FormPage.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1359,
 'destructive': False,
 'body': {}}


def test_post_proj_notinhzlist():
    run_smoke(CASE)
