# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：编辑
方法：POST
路径：/accountDetail/update
来源：src/api/ei-web/projPart.js:1246
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '编辑',
 'method': 'POST',
 'path': '/accountDetail/update',
 'description': '接口名：编辑 | 函数：accountDetailUpdate | API文件：src/api/ei-web/projPart.js:1246 | '
                '来源组件：src/views/businessView/fundallocation/components/update.vue',
 'function': 'accountDetailUpdate',
 'api_file': 'src/api/ei-web/projPart.js:1246',
 'component': 'src/views/businessView/fundallocation/components/update.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2641,
 'destructive': True,
 'body': {}}


def test_post_accountdetail_update():
    run_smoke(CASE)
