# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增资源池
方法：POST
路径：/back/addResouce
来源：src/api/ei-web/resourcePool.js:155
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增资源池',
 'method': 'POST',
 'path': '/back/addResouce',
 'description': '接口名：新增资源池 | 函数：addResouce | API文件：src/api/ei-web/resourcePool.js:155 | '
                '来源组件：src/views/ResourcePool/components/DialogueForm.vue',
 'function': 'addResouce',
 'api_file': 'src/api/ei-web/resourcePool.js:155',
 'component': 'src/views/ResourcePool/components/DialogueForm.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1299,
 'destructive': True,
 'body': {}}


def test_post_back_addresouce():
    run_smoke(CASE)
