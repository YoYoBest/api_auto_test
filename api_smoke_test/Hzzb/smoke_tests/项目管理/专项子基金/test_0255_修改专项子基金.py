# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：修改专项子基金
方法：POST
路径：/fundInfo/addSubFund
来源：src/api/mujijin/index.js:79
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '修改专项子基金',
 'method': 'POST',
 'path': '/fundInfo/addSubFund',
 'description': '接口名：修改专项子基金 | 函数：addSubFund | API文件：src/api/mujijin/index.js:79 | '
                '来源组件：src/views/projPart/childFund/Modify.vue',
 'function': 'addSubFund',
 'api_file': 'src/api/mujijin/index.js:79',
 'component': 'src/views/projPart/childFund/Modify.vue',
 'tags': ['投前管理详情', '专项子基金'],
 'source': 'all_api_map.md',
 'doc_line': 1598,
 'destructive': True,
 'body': {}}


def test_post_fundinfo_addsubfund():
    run_smoke(CASE)
