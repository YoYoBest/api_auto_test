# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取入库申请企业信息
方法：GET
路径：/proj/companyInfo/${enterpriseId}
来源：src/api/ei-web/resourcePool.js:26
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取入库申请企业信息',
 'method': 'GET',
 'path': '/proj/companyInfo/${enterpriseId}',
 'description': '接口名：获取入库申请企业信息 | 函数：getStockInfo | API文件：src/api/ei-web/resourcePool.js:26 | '
                '来源组件：src/views/ResourcePool/components/ProjectList.vue',
 'function': 'getStockInfo',
 'api_file': 'src/api/ei-web/resourcePool.js:26',
 'component': 'src/views/ResourcePool/components/ProjectList.vue',
 'tags': ['PreProject', 'PreProject'],
 'source': 'all_api_map.md',
 'doc_line': 1317,
 'destructive': False,
 'body': {}}


def test_get_proj_companyinfo_enterpriseid():
    run_smoke(CASE)
