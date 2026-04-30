# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投后出资主体列表
方法：POST
路径：/afterFunder/list
来源：src/api/ei-web/resourcePool.js:50
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投后出资主体列表',
 'method': 'POST',
 'path': '/afterFunder/list',
 'description': '接口名：投后出资主体列表 | 函数：afterFunderList | API文件：src/api/ei-web/resourcePool.js:50 | '
                '来源组件：src/views/projPart/projList/enterprise.vue',
 'function': 'afterFunderList',
 'api_file': 'src/api/ei-web/resourcePool.js:50',
 'component': 'src/views/projPart/projList/enterprise.vue',
 'tags': ['ProjectManage', '项目投后管理'],
 'source': 'all_api_map.md',
 'doc_line': 1479,
 'destructive': False,
 'body': {}}


def test_post_afterfunder_list():
    run_smoke(CASE)
