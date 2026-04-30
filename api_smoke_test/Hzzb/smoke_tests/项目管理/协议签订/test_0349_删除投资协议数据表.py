# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：删除投资协议数据表
方法：DELETE
路径：/contractFile/deleteAggree/${id}
来源：src/api/ei-web/projPart.js:845
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '删除投资协议数据表',
 'method': 'DELETE',
 'path': '/contractFile/deleteAggree/${id}',
 'description': '接口名：删除投资协议数据表 | 函数：contractFiledeleteAggree | '
                'API文件：src/api/ei-web/projPart.js:845 | '
                '来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue',
 'function': 'contractFiledeleteAggree',
 'api_file': 'src/api/ei-web/projPart.js:845',
 'component': 'src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue',
 'tags': ['投前管理详情', '协议签订'],
 'source': 'all_api_map.md',
 'doc_line': 2188,
 'destructive': True,
 'body': {}}


def test_delete_contractfile_deleteaggree_id():
    run_smoke(CASE)
