# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除资源池
方法：DELETE
路径：/proj/deletePool/${id}
来源：src/api/ei-web/resourcePool.js:19
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除资源池',
 'method': 'DELETE',
 'path': '/proj/deletePool/${id}',
 'description': '接口名：删除资源池 | 函数：deleteProject | API文件：src/api/ei-web/resourcePool.js:19 | '
                '来源组件：src/views/ResourcePool/components/ProjectList.vue',
 'function': 'deleteProject',
 'api_file': 'src/api/ei-web/resourcePool.js:19',
 'component': 'src/views/ResourcePool/components/ProjectList.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1311,
 'destructive': True,
 'body': {}}


def test_delete_proj_deletepool_id():
    run_smoke(CASE)
