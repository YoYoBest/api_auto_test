# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：项目出资主体列表
方法：POST
路径：/back/innovateFund
来源：src/api/ei-web/resourcePool.js:168
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '项目出资主体列表',
 'method': 'POST',
 'path': '/back/innovateFund',
 'description': '接口名：项目出资主体列表 | 函数：innovateFund | API文件：src/api/ei-web/resourcePool.js:168 | '
                '来源组件：src/views/ResourcePool/components/FormPage.vue',
 'function': 'innovateFund',
 'api_file': 'src/api/ei-web/resourcePool.js:168',
 'component': 'src/views/ResourcePool/components/FormPage.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1353,
 'destructive': False,
 'body': {}}


def test_post_back_innovatefund():
    run_smoke(CASE)
