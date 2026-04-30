# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：保存基金注销详细信息
方法：POST
路径：/projStop/save
来源：src/api/project/index.js:247
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '保存基金注销详细信息',
 'method': 'POST',
 'path': '/projStop/save',
 'description': '接口名：保存基金注销详细信息 | 函数：saveStop | API文件：src/api/project/index.js:247 | '
                '来源组件：src/views/projPart/projList/card/index.vue',
 'function': 'saveStop',
 'api_file': 'src/api/project/index.js:247',
 'component': 'src/views/projPart/projList/card/index.vue',
 'tags': ['ProjectManage', '项目投前管理'],
 'source': 'all_api_map.md',
 'doc_line': 1441,
 'destructive': True,
 'body': {}}


def test_post_projstop_save():
    run_smoke(CASE)
