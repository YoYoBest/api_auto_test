# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：查询战略性新兴产业
方法：GET
路径：/commTNew/getCommTNewList?id=${id}
来源：src/api/zijijin/index.js:768
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '查询战略性新兴产业',
 'method': 'GET',
 'path': '/commTNew/getCommTNewList?id=${id}',
 'description': '接口名：查询战略性新兴产业 | 函数：getCommTNewList | API文件：src/api/zijijin/index.js:768 | '
                '来源组件：src/views/projPart/projList/Modify.vue',
 'function': 'getCommTNewList',
 'api_file': 'src/api/zijijin/index.js:768',
 'component': 'src/views/projPart/projList/Modify.vue',
 'tags': ['ProjectManage', '项目投后管理'],
 'source': 'all_api_map.md',
 'doc_line': 1497,
 'destructive': False,
 'body': {}}


def test_get_commtnew_getcommtnewlist_id_id():
    run_smoke(CASE)
