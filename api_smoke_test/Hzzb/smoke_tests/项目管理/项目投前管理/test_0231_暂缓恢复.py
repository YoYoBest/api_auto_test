# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：暂缓恢复
方法：POST
路径：/projStop/recover
来源：src/api/project/index.js:255
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '暂缓恢复',
 'method': 'POST',
 'path': '/projStop/recover',
 'description': '接口名：暂缓恢复 | 函数：recoverStop | API文件：src/api/project/index.js:255 | '
                '来源组件：src/views/projPart/projList/card/index.vue',
 'function': 'recoverStop',
 'api_file': 'src/api/project/index.js:255',
 'component': 'src/views/projPart/projList/card/index.vue',
 'tags': ['ProjectManage', '项目投前管理'],
 'source': 'all_api_map.md',
 'doc_line': 1447,
 'destructive': False,
 'body': {}}


def test_post_projstop_recover():
    run_smoke(CASE)
