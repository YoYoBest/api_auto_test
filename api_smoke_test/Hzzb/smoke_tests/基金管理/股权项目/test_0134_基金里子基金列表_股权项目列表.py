# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金里子基金列表/股权项目列表
方法：POST
路径：/proj/projInFundList
来源：src/api/mujijin/index.js:376
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金里子基金列表/股权项目列表',
 'method': 'POST',
 'path': '/proj/projInFundList',
 'description': '接口名：基金里子基金列表/股权项目列表 | 函数：projInFundList | API文件：src/api/mujijin/index.js:376 | '
                '来源组件：src/views/fundPlat/equityProj/index.vue',
 'function': 'projInFundList',
 'api_file': 'src/api/mujijin/index.js:376',
 'component': 'src/views/fundPlat/equityProj/index.vue',
 'tags': ['基金详情', '股权项目'],
 'source': 'all_api_map.md',
 'doc_line': 838,
 'destructive': False,
 'body': {}}


def test_post_proj_projinfundlist():
    run_smoke(CASE)
