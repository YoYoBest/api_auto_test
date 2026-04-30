# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金信息列表
方法：POST
路径：/fundInfo/allFundList
来源：src/api/mujijin/index.js:21
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金信息列表',
 'method': 'POST',
 'path': '/fundInfo/allFundList',
 'description': '接口名：基金信息列表 | 函数：allFundList | API文件：src/api/mujijin/index.js:21 | '
                '来源组件：src/views/fundPlat/personnelAssignment/components/update.vue',
 'function': 'allFundList',
 'api_file': 'src/api/mujijin/index.js:21',
 'component': 'src/views/fundPlat/personnelAssignment/components/update.vue',
 'tags': ['基金详情', '委派人员管理'],
 'source': 'all_api_map.md',
 'doc_line': 1124,
 'destructive': False,
 'body': {}}


def test_post_fundinfo_allfundlist():
    run_smoke(CASE)
