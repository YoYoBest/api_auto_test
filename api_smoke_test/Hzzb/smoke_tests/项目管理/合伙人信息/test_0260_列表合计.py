# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：列表合计
方法：GET
路径：/inveDetail/totalDetail/${fundId}
来源：src/api/zijijin/index.js:775
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '列表合计',
 'method': 'GET',
 'path': '/inveDetail/totalDetail/${fundId}',
 'description': '接口名：列表合计 | 函数：totalDetail | API文件：src/api/zijijin/index.js:775 | '
                '来源组件：src/views/fundPlat/InvestorInformation/index.vue',
 'function': 'totalDetail',
 'api_file': 'src/api/zijijin/index.js:775',
 'component': 'src/views/fundPlat/InvestorInformation/index.vue',
 'tags': ['投前管理详情', '合伙人信息'],
 'source': 'all_api_map.md',
 'doc_line': 1632,
 'destructive': False,
 'body': {}}


def test_get_invedetail_totaldetail_fundid():
    run_smoke(CASE)
