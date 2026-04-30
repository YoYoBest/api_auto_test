# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取返投认定填报信息详情
方法：GET
路径：/backfill/detail/${id}
来源：src/api/mujijin/index.js:438
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取返投认定填报信息详情',
 'method': 'GET',
 'path': '/backfill/detail/${id}',
 'description': '接口名：获取返投认定填报信息详情 | 函数：backfillDetail | API文件：src/api/mujijin/index.js:438 | '
                '来源组件：src/views/fundPlat/reinvestProj/update.vue',
 'function': 'backfillDetail',
 'api_file': 'src/api/mujijin/index.js:438',
 'component': 'src/views/fundPlat/reinvestProj/update.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 768,
 'destructive': False,
 'body': {}}


def test_get_backfill_detail_id():
    run_smoke(CASE)
