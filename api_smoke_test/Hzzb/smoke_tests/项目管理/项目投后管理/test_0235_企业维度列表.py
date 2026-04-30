# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：企业维度列表
方法：POST
路径：/proj/afterList
来源：src/api/project/index.js:38
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '企业维度列表',
 'method': 'POST',
 'path': '/proj/afterList',
 'description': '接口名：企业维度列表 | 函数：projafterList | API文件：src/api/project/index.js:38 | '
                '来源组件：src/views/projPart/projList/enterprise.vue',
 'function': 'projafterList',
 'api_file': 'src/api/project/index.js:38',
 'component': 'src/views/projPart/projList/enterprise.vue',
 'tags': ['ProjectManage', '项目投后管理'],
 'source': 'all_api_map.md',
 'doc_line': 1473,
 'destructive': False,
 'body': {}}


def test_post_proj_afterlist():
    run_smoke(CASE)
