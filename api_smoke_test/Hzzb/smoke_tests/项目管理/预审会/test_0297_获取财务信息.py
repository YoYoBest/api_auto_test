# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取财务信息
方法：GET
路径：/meetingDetail/financeDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}
来源：src/api/ei-web/projPart.js:169
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取财务信息',
 'method': 'GET',
 'path': '/meetingDetail/financeDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}',
 'description': '接口名：获取财务信息 | 函数：meetingDetailfinanceDeatil | API文件：src/api/ei-web/projPart.js:169 '
                '| 来源组件：src/views/projPart/projInveMeeting/components/feedback.vue',
 'function': 'meetingDetailfinanceDeatil',
 'api_file': 'src/api/ei-web/projPart.js:169',
 'component': 'src/views/projPart/projInveMeeting/components/feedback.vue',
 'tags': ['投前管理详情', '预审会'],
 'source': 'all_api_map.md',
 'doc_line': 1860,
 'destructive': False,
 'body': {}}


def test_get_meetingdetail_financedeatil_businessid_businessid_detailid_detailid_meetingtype_():
    run_smoke(CASE)
