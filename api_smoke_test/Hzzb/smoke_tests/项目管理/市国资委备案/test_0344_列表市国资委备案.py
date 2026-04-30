# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：列表市国资委备案
方法：POST
路径：/assetsRecord/list
来源：src/api/ei-web/businessView.js:736
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '列表市国资委备案',
 'method': 'POST',
 'path': '/assetsRecord/list',
 'description': '接口名：列表市国资委备案 | 函数：assetsRecordList | API文件：src/api/ei-web/businessView.js:736 | '
                '来源组件：src/views/projPart/projAssetsRecord/index.vue',
 'function': 'assetsRecordList',
 'api_file': 'src/api/ei-web/businessView.js:736',
 'component': 'src/views/projPart/projAssetsRecord/index.vue',
 'tags': ['投前管理详情', '市国资委备案'],
 'source': 'all_api_map.md',
 'doc_line': 2156,
 'destructive': False,
 'body': {}}


def test_post_assetsrecord_list():
    run_smoke(CASE)
