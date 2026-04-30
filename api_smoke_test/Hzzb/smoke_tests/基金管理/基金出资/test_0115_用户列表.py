# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：用户列表
方法：GET
路径：/api/user/getUserListPage
来源：src/api/ei-web/resourcePool.js:131
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '用户列表',
 'method': 'GET',
 'path': '/api/user/getUserListPage',
 'description': '接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | '
                '来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue、src/views/fundPlat/reinvestProj/update.vue',
 'function': 'getMangerPerson',
 'api_file': 'src/api/ei-web/resourcePool.js:131',
 'component': 'src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue、src/views/fundPlat/reinvestProj/update.vue',
 'tags': ['基金详情', '基金出资'],
 'source': 'all_api_map.md',
 'doc_line': 720,
 'destructive': False,
 'body': {}}


def test_get_api_user_getuserlistpage():
    run_smoke(CASE)
