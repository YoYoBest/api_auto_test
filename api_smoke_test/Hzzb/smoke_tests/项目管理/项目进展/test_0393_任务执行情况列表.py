# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：任务执行情况列表
方法：GET
路径：/projectdebriefing/list
来源：src/api/ei-web/projPart.js:1835
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '任务执行情况列表',
 'method': 'GET',
 'path': '/projectdebriefing/list',
 'description': '接口名：任务执行情况列表 | 函数：projProcessList | API文件：src/api/ei-web/projPart.js:1835 | '
                '来源组件：src/views/businessView/projProcess/personS.vue',
 'function': 'projProcessList',
 'api_file': 'src/api/ei-web/projPart.js:1835',
 'component': 'src/views/businessView/projProcess/personS.vue',
 'tags': ['投后管理详情', '项目进展'],
 'source': 'all_api_map.md',
 'doc_line': 2465,
 'destructive': False,
 'body': {}}


def test_get_projectdebriefing_list():
    run_smoke(CASE)
