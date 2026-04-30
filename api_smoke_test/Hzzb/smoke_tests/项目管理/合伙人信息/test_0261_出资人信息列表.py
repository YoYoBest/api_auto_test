# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：出资人信息列表
方法：GET
路径：/inveInfo/inveInfoList
来源：src/api/ei-web/inveManage.js:4
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '出资人信息列表',
 'method': 'GET',
 'path': '/inveInfo/inveInfoList',
 'description': '接口名：出资人信息列表 | 函数：inveInfoList | API文件：src/api/ei-web/inveManage.js:4 | '
                '来源组件：src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue',
 'function': 'inveInfoList',
 'api_file': 'src/api/ei-web/inveManage.js:4',
 'component': 'src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue',
 'tags': ['投前管理详情', '合伙人信息'],
 'source': 'all_api_map.md',
 'doc_line': 1638,
 'destructive': False,
 'body': {}}


def test_get_inveinfo_inveinfolist():
    run_smoke(CASE)
