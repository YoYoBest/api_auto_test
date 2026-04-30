# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：详情
方法：GET
路径：/accountDetail/detail?pkId=${id}
来源：src/api/ei-web/projPart.js:1314
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '详情',
 'method': 'GET',
 'path': '/accountDetail/detail?pkId=${id}',
 'description': '接口名：详情 | 函数：accountDetail | API文件：src/api/ei-web/projPart.js:1314 | '
                '来源组件：src/views/businessView/fundallocation/components/update.vue、src/views/businessView/fundallocation/components/updatedetail.vue',
 'function': 'accountDetail',
 'api_file': 'src/api/ei-web/projPart.js:1314',
 'component': 'src/views/businessView/fundallocation/components/update.vue、src/views/businessView/fundallocation/components/updatedetail.vue',
 'tags': ['投后管理详情', '基金分配'],
 'source': 'all_api_map.md',
 'doc_line': 2647,
 'destructive': False,
 'body': {}}


def test_get_accountdetail_detail_pkid_id():
    run_smoke(CASE)
