# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除
方法：DELETE
路径：/projectdebriefing/delete/${id}
来源：src/api/ei-web/projPart.js:1860
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除',
 'method': 'DELETE',
 'path': '/projectdebriefing/delete/${id}',
 'description': '接口名：删除 | 函数：projProcessDel | API文件：src/api/ei-web/projPart.js:1860 | '
                '来源组件：src/views/businessView/projProcess/personS.vue',
 'function': 'projProcessDel',
 'api_file': 'src/api/ei-web/projPart.js:1860',
 'component': 'src/views/businessView/projProcess/personS.vue',
 'tags': ['投后管理详情', '项目进展'],
 'source': 'all_api_map.md',
 'doc_line': 2477,
 'destructive': True,
 'body': {}}


def test_delete_projectdebriefing_delete_id():
    run_smoke(CASE)
