# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取项目返投信息表详情
方法：GET
路径：/back/detail
来源：src/api/ei-web/reinvestment.js:37
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取项目返投信息表详情',
 'method': 'GET',
 'path': '/back/detail',
 'description': '接口名：获取项目返投信息表详情 | 函数：detailReturnProj | API文件：src/api/ei-web/reinvestment.js:37 | '
                '来源组件：src/views/ResourcePool/components/DialogueForm.vue',
 'function': 'detailReturnProj',
 'api_file': 'src/api/ei-web/reinvestment.js:37',
 'component': 'src/views/ResourcePool/components/DialogueForm.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1305,
 'destructive': False,
 'body': {}}


def test_get_back_detail():
    run_smoke(CASE)
