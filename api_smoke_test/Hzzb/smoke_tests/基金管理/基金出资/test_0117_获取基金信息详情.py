# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取基金信息详情
方法：GET
路径：/fundInfo/detail?fundId=${id}
来源：src/api/mujijin/index.js:87
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取基金信息详情',
 'method': 'GET',
 'path': '/fundInfo/detail?fundId=${id}',
 'description': '接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | '
                '来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/reinvestProj/update.vue',
 'function': 'fundInfoDetail',
 'api_file': 'src/api/mujijin/index.js:87',
 'component': 'src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/reinvestProj/update.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 732,
 'destructive': False,
 'body': {}}


def test_get_fundinfo_detail_fundid_id():
    run_smoke(CASE)
