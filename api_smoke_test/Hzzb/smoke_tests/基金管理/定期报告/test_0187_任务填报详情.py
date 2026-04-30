# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：任务填报详情
方法：GET
路径：/taskFill/detail/${id}
来源：src/api/ei-web/taskFill.js:17
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '任务填报详情',
 'method': 'GET',
 'path': '/taskFill/detail/${id}',
 'description': '接口名：任务填报详情 | 函数：taskDetail | API文件：src/api/ei-web/taskFill.js:17 | '
                '来源组件：src/views/fundPlat/periodicRep/index.vue',
 'function': 'taskDetail',
 'api_file': 'src/api/ei-web/taskFill.js:17',
 'component': 'src/views/fundPlat/periodicRep/index.vue',
 'tags': ['基金详情', '定期报告'],
 'source': 'all_api_map.md',
 'doc_line': 1170,
 'destructive': False,
 'body': {}}


def test_get_taskfill_detail_id():
    run_smoke(CASE)
