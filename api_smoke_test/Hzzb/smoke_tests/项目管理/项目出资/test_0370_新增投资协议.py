# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增投资协议
方法：POST
路径：/contractFile/addAggree
来源：src/api/ei-web/projPart.js:896
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增投资协议',
 'method': 'POST',
 'path': '/contractFile/addAggree',
 'description': '接口名：新增投资协议 | 函数：addAggree | API文件：src/api/ei-web/projPart.js:896 | '
                '来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue',
 'function': 'addAggree',
 'api_file': 'src/api/ei-web/projPart.js:896',
 'component': 'src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2316,
 'destructive': True,
 'body': {}}


def test_post_contractfile_addaggree():
    run_smoke(CASE)
