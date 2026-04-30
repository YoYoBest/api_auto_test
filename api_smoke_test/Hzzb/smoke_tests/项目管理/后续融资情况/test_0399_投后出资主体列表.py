# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：投后出资主体列表
方法：GET
路径：/afterFunder/contributor?enterpriseId=${enterpriseId}&projId=${projId}
来源：src/api/project/index.js:89
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '投后出资主体列表',
 'method': 'GET',
 'path': '/afterFunder/contributor?enterpriseId=${enterpriseId}&projId=${projId}',
 'description': '接口名：投后出资主体列表 | 函数：afterFunderContributor | API文件：src/api/project/index.js:89 | '
                '来源组件：src/views/businessView/Subsequentfinancing/index.vue',
 'function': 'afterFunderContributor',
 'api_file': 'src/api/project/index.js:89',
 'component': 'src/views/businessView/Subsequentfinancing/index.vue',
 'tags': ['投后管理详情', '后续融资情况'],
 'source': 'all_api_map.md',
 'doc_line': 2503,
 'destructive': False,
 'body': {}}


def test_get_afterfunder_contributor_enterpriseid_enterpriseid_projid_projid():
    run_smoke(CASE)
