# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基金管理人列表
方法：POST
路径：/fundMcInfoList
来源：src/api/ei-web/McInfo.js:20
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基金管理人列表',
 'method': 'POST',
 'path': '/fundMcInfoList',
 'description': '接口名：基金管理人列表 | 函数：fundMcInfoList | API文件：src/api/ei-web/McInfo.js:20 | '
                '来源组件：src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue',
 'function': 'fundMcInfoList',
 'api_file': 'src/api/ei-web/McInfo.js:20',
 'component': 'src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue',
 'tags': ['投前管理详情', '项目出资'],
 'source': 'all_api_map.md',
 'doc_line': 2292,
 'destructive': False,
 'body': {}}


def test_post_fundmcinfolist():
    run_smoke(CASE)
