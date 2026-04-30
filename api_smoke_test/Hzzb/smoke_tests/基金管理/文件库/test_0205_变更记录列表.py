# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：变更记录列表
方法：POST
路径：/handleRecord/list
来源：src/api/mujijin/index.js:309
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '变更记录列表',
 'method': 'POST',
 'path': '/handleRecord/list',
 'description': '接口名：变更记录列表 | 函数：recordList | API文件：src/api/mujijin/index.js:309 | '
                '来源组件：src/views/fundPlat/mujijin/component/baseChangeRecord.vue',
 'function': 'recordList',
 'api_file': 'src/api/mujijin/index.js:309',
 'component': 'src/views/fundPlat/mujijin/component/baseChangeRecord.vue',
 'tags': ['基金详情', '文件库'],
 'source': 'all_api_map.md',
 'doc_line': 1284,
 'destructive': False,
 'body': {}}


def test_post_handlerecord_list():
    run_smoke(CASE)
