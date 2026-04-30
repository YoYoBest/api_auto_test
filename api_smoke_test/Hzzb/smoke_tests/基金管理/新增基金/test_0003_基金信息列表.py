# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金信息列表
方法：POST
路径：/fundInfo/list
来源：src/api/mujijin/index.js:12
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
 'path': '/fundInfo/list',
 'description': '接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | '
                '来源组件：src/views/fundPlat/mujijin/component/addFund/FormPage.vue',
 'function': 'fundInfoList',
 'api_file': 'src/api/mujijin/index.js:12',
 'component': 'src/views/fundPlat/mujijin/component/addFund/FormPage.vue',
 'tags': ['新增基金', '新增基金'],
 'source': 'all_api_map.md',
 'doc_line': 17,
 'destructive': False,
 'body': {}}


def test_post_fundinfo_list():
    run_smoke(CASE)
