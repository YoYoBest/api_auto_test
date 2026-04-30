# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：新增基金立项
方法：POST
路径：/meetingDetail/addFundApp
来源：src/api/ei-web/projPart.js:1188
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '新增基金立项',
 'method': 'POST',
 'path': '/meetingDetail/addFundApp',
 'description': '接口名：新增基金立项 | 函数：meetingDetailaddFundApp | API文件：src/api/ei-web/projPart.js:1188 | '
                '来源组件：src/views/fundPlat/fundestablishment/components/update.vue、src/views/fundPlat/fundestablishment/components/updatedetail.vue',
 'function': 'meetingDetailaddFundApp',
 'api_file': 'src/api/ei-web/projPart.js:1188',
 'component': 'src/views/fundPlat/fundestablishment/components/update.vue、src/views/fundPlat/fundestablishment/components/updatedetail.vue',
 'tags': ['基金详情', '基金立项'],
 'source': 'all_api_map.md',
 'doc_line': 184,
 'destructive': True,
 'body': {}}


def test_post_meetingdetail_addfundapp():
    run_smoke(CASE)
