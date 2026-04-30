# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投资协议数据表列表
方法：GET
路径：/contractFile/listAggree
来源：src/api/ei-web/projPart.js:823
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投资协议数据表列表',
 'method': 'GET',
 'path': '/contractFile/listAggree',
 'description': '接口名：投资协议数据表列表 | 函数：contractFilelistAggree | API文件：src/api/ei-web/projPart.js:823 '
                '| '
                '来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue',
 'function': 'contractFilelistAggree',
 'api_file': 'src/api/ei-web/projPart.js:823',
 'component': 'src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue',
 'tags': ['投前管理详情', '协议签订'],
 'source': 'all_api_map.md',
 'doc_line': 2182,
 'destructive': False,
 'body': {}}


def test_get_contractfile_listaggree():
    run_smoke(CASE)
