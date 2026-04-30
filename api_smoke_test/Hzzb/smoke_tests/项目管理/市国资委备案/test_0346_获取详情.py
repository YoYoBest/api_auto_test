# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取详情
方法：GET
路径：/assetsRecord/detail/${id}
来源：src/api/ei-web/businessView.js:744
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取详情',
 'method': 'GET',
 'path': '/assetsRecord/detail/${id}',
 'description': '接口名：获取详情 | 函数：assetsRecordDetail | API文件：src/api/ei-web/businessView.js:744 | '
                '来源组件：src/views/projPart/projAssetsRecord/components/form.vue',
 'function': 'assetsRecordDetail',
 'api_file': 'src/api/ei-web/businessView.js:744',
 'component': 'src/views/projPart/projAssetsRecord/components/form.vue',
 'tags': ['投前管理详情', '市国资委备案'],
 'source': 'all_api_map.md',
 'doc_line': 2168,
 'destructive': False,
 'body': {}}


def test_get_assetsrecord_detail_id():
    run_smoke(CASE)
