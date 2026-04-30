# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：会议案名称获取接口
方法：GET
路径：/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}
来源：src/api/ei-web/projPart.js:58
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '会议案名称获取接口',
 'method': 'GET',
 'path': '/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}',
 'description': '接口名：会议案名称获取接口 | 函数：meetingDetailgenerateName | '
                'API文件：src/api/ei-web/projPart.js:58 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue',
 'function': 'meetingDetailgenerateName',
 'api_file': 'src/api/ei-web/projPart.js:58',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue',
 'tags': ['基金详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 456,
 'destructive': False,
 'body': {}}


def test_get_meetingdetail_generatename_businessid_projid_meetingtype_meetingtype():
    run_smoke(CASE)
