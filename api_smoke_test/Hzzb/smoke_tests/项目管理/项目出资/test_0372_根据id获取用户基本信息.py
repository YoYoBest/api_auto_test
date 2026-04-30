# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：根据id获取用户基本信息
方法：GET
路径：/getUserInformation?id=${id}
来源：src/api/user.js:73
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '根据id获取用户基本信息',
 'method': 'GET',
 'path': '/getUserInformation?id=${id}',
 'description': '接口名：根据id获取用户基本信息 | 函数：getUserInformation | API文件：src/api/user.js:73 | '
                '来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue',
 'function': 'getUserInformation',
 'api_file': 'src/api/user.js:73',
 'component': 'src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2328,
 'destructive': False,
 'body': {}}


def test_get_getuserinformation_id_id_id():
    run_smoke(CASE)
