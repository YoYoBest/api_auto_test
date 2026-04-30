# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增返投认定填报信息
方法：POST
路径：/backfill/add
来源：src/api/mujijin/index.js:425
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增返投认定填报信息',
 'method': 'POST',
 'path': '/backfill/add',
 'description': '接口名：新增返投认定填报信息 | 函数：backfillAdd | API文件：src/api/mujijin/index.js:425 | '
                '来源组件：src/views/fundPlat/reinvestProj/update.vue',
 'function': 'backfillAdd',
 'api_file': 'src/api/mujijin/index.js:425',
 'component': 'src/views/fundPlat/reinvestProj/update.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 762,
 'destructive': True,
 'body': {}}


def test_post_backfill_add():
    run_smoke(CASE)
