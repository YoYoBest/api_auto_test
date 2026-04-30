# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除
方法：DELETE
路径：/assetsRecord/delete/${id}
来源：src/api/ei-web/businessView.js:759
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
 'path': '/assetsRecord/delete/${id}',
 'description': '接口名：删除 | 函数：assetsRecordDelete | API文件：src/api/ei-web/businessView.js:759 | '
                '来源组件：src/views/projPart/projAssetsRecord/index.vue',
 'function': 'assetsRecordDelete',
 'api_file': 'src/api/ei-web/businessView.js:759',
 'component': 'src/views/projPart/projAssetsRecord/index.vue',
 'tags': ['投前管理详情', '市国资委备案'],
 'source': 'all_api_map.md',
 'doc_line': 2162,
 'destructive': True,
 'body': {}}


def test_delete_assetsrecord_delete_id():
    run_smoke(CASE)
