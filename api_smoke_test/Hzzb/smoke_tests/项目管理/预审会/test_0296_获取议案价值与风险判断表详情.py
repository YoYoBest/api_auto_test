# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：获取议案价值与风险判断表详情
方法：GET
路径：/meetingDetail/riskDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}
来源：src/api/ei-web/projPart.js:157
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '获取议案价值与风险判断表详情',
 'method': 'GET',
 'path': '/meetingDetail/riskDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}',
 'description': '接口名：获取议案价值与风险判断表详情 | 函数：meetingDetailriskDeatil | '
                'API文件：src/api/ei-web/projPart.js:157 | '
                '来源组件：src/views/projPart/projInveMeeting/components/feedback.vue',
 'function': 'meetingDetailriskDeatil',
 'api_file': 'src/api/ei-web/projPart.js:157',
 'component': 'src/views/projPart/projInveMeeting/components/feedback.vue',
 'tags': ['投前管理详情', '预审会'],
 'source': 'all_api_map.md',
 'doc_line': 1854,
 'destructive': False,
 'body': {}}


def test_get_meetingdetail_riskdeatil_businessid_businessid_detailid_detailid_meetingtype_mee():
    run_smoke(CASE)
