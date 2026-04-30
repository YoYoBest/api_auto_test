# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金新增投资协议
方法：POST
路径：/contractFile/addFundAggree
来源：src/api/ei-web/projPart.js:903
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金新增投资协议',
 'method': 'POST',
 'path': '/contractFile/addFundAggree',
 'description': '接口名：基金新增投资协议 | 函数：addFundAggree | API文件：src/api/ei-web/projPart.js:903 | '
                '来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue',
 'function': 'addFundAggree',
 'api_file': 'src/api/ei-web/projPart.js:903',
 'component': 'src/views/fundPlat/mujijin/investmentAgreement/components/update.vue',
 'tags': ['基金详情', '协议签订'],
 'source': 'all_api_map.md',
 'doc_line': 658,
 'destructive': True,
 'body': {}}


def test_post_contractfile_addfundaggree():
    run_smoke(CASE)
