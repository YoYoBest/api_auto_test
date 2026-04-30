# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：保存
方法：POST
路径：/assetsRecord/save
来源：src/api/ei-web/businessView.js:751
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '保存',
 'method': 'POST',
 'path': '/assetsRecord/save',
 'description': '接口名：保存 | 函数：assetsRecordSave | API文件：src/api/ei-web/businessView.js:751 | '
                '来源组件：src/views/projPart/projAssetsRecord/components/form.vue',
 'function': 'assetsRecordSave',
 'api_file': 'src/api/ei-web/businessView.js:751',
 'component': 'src/views/projPart/projAssetsRecord/components/form.vue',
 'tags': ['投前管理详情', '市国资委备案'],
 'source': 'all_api_map.md',
 'doc_line': 2174,
 'destructive': True,
 'body': {}}


def test_post_assetsrecord_save():
    run_smoke(CASE)
