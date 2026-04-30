# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增
方法：POST
路径：/accountDetail/add
来源：src/api/ei-web/projPart.js:1239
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
 'path': '/accountDetail/add',
 'description': '接口名：新增 | 函数：accountDetailAdd | API文件：src/api/ei-web/projPart.js:1239 | '
                '来源组件：src/views/businessView/fundallocation/components/update.vue',
 'function': 'accountDetailAdd',
 'api_file': 'src/api/ei-web/projPart.js:1239',
 'component': 'src/views/businessView/fundallocation/components/update.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2635,
 'destructive': True,
 'body': {}}


def test_post_accountdetail_add():
    run_smoke(CASE)
