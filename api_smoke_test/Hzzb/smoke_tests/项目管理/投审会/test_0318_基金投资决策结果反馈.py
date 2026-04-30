# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金投资决策结果反馈
方法：POST
路径：/meetingDetail/resultFeedBack
来源：src/api/ei-web/projPart.js:237
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金投资决策结果反馈',
 'method': 'POST',
 'path': '/meetingDetail/resultFeedBack',
 'description': '接口名：基金投资决策结果反馈 | 函数：meetingDetailresultFeedBack | '
                'API文件：src/api/ei-web/projPart.js:237 | '
                '来源组件：src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue',
 'function': 'meetingDetailresultFeedBack',
 'api_file': 'src/api/ei-web/projPart.js:237',
 'component': 'src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue',
 'tags': ['投前管理详情', '投审会'],
 'source': 'all_api_map.md',
 'doc_line': 1990,
 'destructive': False,
 'body': {}}


def test_post_meetingdetail_resultfeedback():
    run_smoke(CASE)
