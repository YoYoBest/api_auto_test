# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金最近一条审核成功的返投认定数据预览
方法：POST
路径：/backfill/lastSuccessOverview
来源：src/api/mujijin/index.js:411
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金最近一条审核成功的返投认定数据预览',
 'method': 'POST',
 'path': '/backfill/lastSuccessOverview',
 'description': '接口名：基金最近一条审核成功的返投认定数据预览 | 函数：lastSuccessOverview | '
                'API文件：src/api/mujijin/index.js:411 | '
                '来源组件：src/views/fundPlat/reinvestProj/index.vue',
 'function': 'lastSuccessOverview',
 'api_file': 'src/api/mujijin/index.js:411',
 'component': 'src/views/fundPlat/reinvestProj/index.vue',
 'tags': ['基金详情', '返投项目'],
 'source': 'all_api_map.md',
 'doc_line': 932,
 'destructive': False,
 'body': {}}


def test_post_backfill_lastsuccessoverview():
    run_smoke(CASE)
