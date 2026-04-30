# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：返回基本信息
方法：GET
路径：/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}
来源：src/api/ei-web/projPart.js:93
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '返回基本信息',
 'method': 'GET',
 'path': '/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}',
 'description': '接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | '
                '来源组件：src/views/projPart/projInveMeeting/index.vue、src/views/projPart/projInveMeeting/components/update.vue、src/views/projPart/projInveMeeting/components/updatedetail.vue、src/views/projPart/projInveMeeting/components/feedback.vue',
 'function': 'backUpgetBaseInfo',
 'api_file': 'src/api/ei-web/projPart.js:93',
 'component': 'src/views/projPart/projInveMeeting/index.vue、src/views/projPart/projInveMeeting/components/update.vue、src/views/projPart/projInveMeeting/components/updatedetail.vue、src/views/projPart/projInveMeeting/components/feedback.vue',
 'tags': ['投前管理详情', '预审会'],
 'source': 'all_api_map.md',
 'doc_line': 1770,
 'destructive': False,
 'body': {}}


def test_get_backup_getbaseinfo_businessid_businessid_businesstype_businesstype():
    run_smoke(CASE)
