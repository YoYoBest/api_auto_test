# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：资源池删除
方法：DELETE
路径：/back/deletePool/${id}
来源：src/api/ei-web/resourcePool.js:162
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '资源池删除',
 'method': 'DELETE',
 'path': '/back/deletePool/${id}',
 'description': '接口名：资源池删除 | 函数：deletePool | API文件：src/api/ei-web/resourcePool.js:162 | '
                '来源组件：src/views/ResourcePool/components/ProjectList.vue',
 'function': 'deletePool',
 'api_file': 'src/api/ei-web/resourcePool.js:162',
 'component': 'src/views/ResourcePool/components/ProjectList.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1335,
 'destructive': True,
 'body': {}}


def test_delete_back_deletepool_id():
    run_smoke(CASE)
