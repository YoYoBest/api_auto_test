# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金里招商引资项目列表
方法：POST
路径：/proj/attractProjInFundList
来源：src/api/mujijin/index.js:397
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金里招商引资项目列表',
 'method': 'POST',
 'path': '/proj/attractProjInFundList',
 'description': '接口名：基金里招商引资项目列表 | 函数：attractProjInFundList | API文件：src/api/mujijin/index.js:397 | '
                '来源组件：src/views/fundPlat/attractInvestment/index.vue',
 'function': 'attractProjInFundList',
 'api_file': 'src/api/mujijin/index.js:397',
 'component': 'src/views/fundPlat/attractInvestment/index.vue',
 'tags': ['基金详情', '招商引资'],
 'source': 'all_api_map.md',
 'doc_line': 858,
 'destructive': False,
 'body': {}}


def test_post_proj_attractprojinfundlist():
    run_smoke(CASE)
