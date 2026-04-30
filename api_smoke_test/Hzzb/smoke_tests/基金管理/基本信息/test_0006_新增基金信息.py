# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增基金信息
方法：POST
路径：/fundInfo/add
来源：src/api/mujijin/index.js:71
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增基金信息',
 'method': 'POST',
 'path': '/fundInfo/add',
 'description': '接口名：新增基金信息 | 函数：fundInfoSave | API文件：src/api/mujijin/index.js:71 | '
                '来源组件：src/views/fundPlat/mujijin/component/View.vue、src/views/fundPlat/mujijin/component/Modify.vue',
 'function': 'fundInfoSave',
 'api_file': 'src/api/mujijin/index.js:71',
 'component': 'src/views/fundPlat/mujijin/component/View.vue、src/views/fundPlat/mujijin/component/Modify.vue',
 'tags': ['基金详情', '基本信息'],
 'source': 'all_api_map.md',
 'doc_line': 38,
 'destructive': True,
 'body': {}}


def test_post_fundinfo_add():
    run_smoke(CASE)
