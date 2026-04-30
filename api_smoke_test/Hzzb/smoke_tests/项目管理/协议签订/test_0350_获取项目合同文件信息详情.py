# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取项目合同文件信息详情
方法：GET
路径：/contractFile/detail/${id}
来源：src/api/ei-web/projPart.js:858
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取项目合同文件信息详情',
 'method': 'GET',
 'path': '/contractFile/detail/${id}',
 'description': '接口名：获取项目合同文件信息详情 | 函数：contractFiledetail | API文件：src/api/ei-web/projPart.js:858 | '
                '来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue',
 'function': 'contractFiledetail',
 'api_file': 'src/api/ei-web/projPart.js:858',
 'component': 'src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue',
 'tags': ['投前管理详情', '协议签订'],
 'source': 'all_api_map.md',
 'doc_line': 2194,
 'destructive': False,
 'body': {}}


def test_get_contractfile_detail_id():
    run_smoke(CASE)
