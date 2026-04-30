# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金立项列表
方法：POST
路径：/meetingDetail/fundAppList
来源：src/api/zijijin/index.js:150
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金立项列表',
 'method': 'POST',
 'path': '/meetingDetail/fundAppList',
 'description': '接口名：基金立项列表 | 函数：meetingDetailfundAppList | API文件：src/api/zijijin/index.js:150 | '
                '来源组件：src/views/fundPlat/fundestablishment/index.vue',
 'function': 'meetingDetailfundAppList',
 'api_file': 'src/api/zijijin/index.js:150',
 'component': 'src/views/fundPlat/fundestablishment/index.vue',
 'tags': ['基金详情', '基金立项'],
 'source': 'all_api_map.md',
 'doc_line': 154,
 'destructive': False,
 'body': {}}


def test_post_meetingdetail_fundapplist():
    run_smoke(CASE)
