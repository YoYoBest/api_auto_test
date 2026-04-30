# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：子基金/股权项目数据概览
方法：GET
路径：/proj/fundOverview
来源：src/api/mujijin/index.js:383
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '子基金/股权项目数据概览',
 'method': 'GET',
 'path': '/proj/fundOverview',
 'description': '接口名：子基金/股权项目数据概览 | 函数：fundOverview | API文件：src/api/mujijin/index.js:383 | '
                '来源组件：src/views/fundPlat/equityProj/index.vue',
 'function': 'fundOverview',
 'api_file': 'src/api/mujijin/index.js:383',
 'component': 'src/views/fundPlat/equityProj/index.vue',
 'tags': ['基金详情', '股权项目'],
 'source': 'all_api_map.md',
 'doc_line': 844,
 'destructive': False,
 'body': {}}


def test_get_proj_fundoverview():
    run_smoke(CASE)
