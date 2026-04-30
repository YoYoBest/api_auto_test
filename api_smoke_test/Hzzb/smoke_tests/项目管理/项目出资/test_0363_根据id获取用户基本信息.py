# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：根据id获取用户基本信息
方法：GET
路径：/getLastUserInfo
来源：src/api/user.js:10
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
 'path': '/getLastUserInfo',
 'description': '接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | '
                '来源组件：src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue',
 'function': 'getPassport',
 'api_file': 'src/api/user.js:10',
 'component': 'src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2274,
 'destructive': False,
 'body': {}}


def test_get_getlastuserinfo_id():
    run_smoke(CASE)
