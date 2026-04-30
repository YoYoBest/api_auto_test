# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除人才引进数据表
方法：DELETE
路径：/person/delete/${id}
来源：src/api/ei-web/reinvestment.js:89
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除人才引进数据表',
 'method': 'DELETE',
 'path': '/person/delete/${id}',
 'description': '接口名：删除人才引进数据表 | 函数：personDel | API文件：src/api/ei-web/reinvestment.js:89 | '
                '来源组件：src/views/fundPlat/attract/index.vue',
 'function': 'personDel',
 'api_file': 'src/api/ei-web/reinvestment.js:89',
 'component': 'src/views/fundPlat/attract/index.vue',
 'tags': ['基金详情', '招商引资'],
 'source': 'all_api_map.md',
 'doc_line': 876,
 'destructive': True,
 'body': {}}


def test_delete_person_delete_id():
    run_smoke(CASE)
