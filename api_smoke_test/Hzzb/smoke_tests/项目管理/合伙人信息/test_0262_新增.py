# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增
方法：POST
路径：/inveDetail/add
来源：src/api/ei-web/projPart.js:1260
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增',
 'method': 'POST',
 'path': '/inveDetail/add',
 'description': '接口名：新增 | 函数：inveDetailadd | API文件：src/api/ei-web/projPart.js:1260 | '
                '来源组件：src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue',
 'function': 'inveDetailadd',
 'api_file': 'src/api/ei-web/projPart.js:1260',
 'component': 'src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue',
 'tags': ['投前管理详情', '合伙人信息'],
 'source': 'all_api_map.md',
 'doc_line': 1644,
 'destructive': True,
 'body': {}}


def test_post_invedetail_add():
    run_smoke(CASE)
