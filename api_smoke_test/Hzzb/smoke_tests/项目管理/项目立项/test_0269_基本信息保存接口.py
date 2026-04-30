# -*- coding: utf-8 -*-
"""
自动生成的接口冒烟测试。

接口：基本信息保存接口
方法：POST
路径：/backUp/saveBaseInfo
来源：src/api/ei-web/projPart.js:78
"""

from pathlib import Path
import sys


for parent in Path(__file__).resolve().parents:
    if (parent / "smoke_client.py").exists():
        sys.path.insert(0, str(parent))
        break

from smoke_client import run_smoke


CASE = {'name': '基本信息保存接口',
 'method': 'POST',
 'path': '/backUp/saveBaseInfo',
 'description': '接口名：基本信息保存接口 | 函数：backUpsaveBaseInfo | API文件：src/api/ei-web/projPart.js:78 | '
                '来源组件：src/views/projPart/fundestablishment/components/update.vue、src/views/projPart/fundestablishment/components/updatedetail.vue',
 'function': 'backUpsaveBaseInfo',
 'api_file': 'src/api/ei-web/projPart.js:78',
 'component': 'src/views/projPart/fundestablishment/components/update.vue、src/views/projPart/fundestablishment/components/updatedetail.vue',
 'tags': ['投前管理详情', '项目立项'],
 'source': 'all_api_map.md',
 'doc_line': 1688,
 'destructive': True,
 'body': {}}


def test_post_backup_savebaseinfo():
    run_smoke(CASE)
