---
name: api_code_auto
description: 面向 HZZB `ei-view` 前端源码的接口反查技能。适用于按页面入口、router、Title/value-title、tab 文案等线索，从 `src/views` / `src/api` 反查模块接口并输出 Markdown；支持登录页面/认证链路、`FundManage` 新增基金、`fundPlat/dueDiligence` 基金详情，以及 `PreProject`、`ProjectManage`、`projDetail`、`businessDetail` 四类页面；支持把结果追加到现有 `all_api_map.md`。
---

# Code Auto API

优先用这个 skill 处理下面这类任务：

- “根据前端页面源码反查接口”
- “按模块 title 输出接口 md”
- “从 router 里的页面入口追踪到组件，再找接口”
- “把新的页面接口继续追加到 all_api_map.md”

默认项目路径、输出路径、工具路径见 [references/fund-workflows.md](references/fund-workflows.md)。

## 先做什么

1. 先确认前端项目根目录，默认是 `D:\Auto_Testing\Project_Purvar\HZZB\ei-view`。
2. 优先运行 `scripts/extract_frontend_page_apis.py`，不要手工逐个组件抄接口。
3. 先看脚本生成的 `*_api_map.md` / `*_api_map.json`，确认模块名和接口归属是否合理。
4. 需要继续汇总到已有总表时，务必带上 `--append-combined`，这样会把新场景追加到 `all_api_map.md` 和 `all_api_doc_tool_input.txt`；如果同名场景已存在，则自动替换为最新内容，避免总表保留旧排序或旧接口。
5. `all_api_doc_tool_input.txt` 也要按本次生成结果的源码顺序重建；旧接口行不要保留。页面场景之间同一接口在不同业务模块命中时分别保留，但 `frontend-url-match` 是补漏清单：如果同一个 `method + 归一化 path` 已经出现在登录、基金、项目等页面模块中，最后的 `frontend-url-match` 汇总里要过滤掉；同一个最终二级模块内仍按 `一级模块 + 二级模块 + method + 归一化 path` 过滤重复接口。
5. 最终交付优先使用 `file:///D:/Auto_Testing/ai_skill_lib/API/api_doc_tool/index.html`。该工具现在已经支持导入 Markdown，可直接导入 `*_api_map.md` 或 `all_api_map.md`。
6. 如果当前环境无法实际打开本地 HTML 页面，就直接使用脚本输出的 Markdown 作为最终结果，并在答复里说明。

## 快速命令

```powershell
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario login --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario add-fund --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario fund-detail --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario pre-project --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario project-manage --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario proj-detail --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario business-detail --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario frontend-url-match --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario project-pages --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
python .\scripts\extract_frontend_page_apis.py --project-root D:\Auto_Testing\Project_Purvar\HZZB\ei-view --scenario all --output-dir D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs --append-combined
```

如果当前环境没有 `python` 命令，先调用 Codex 的 `load_workspace_dependencies`，再使用返回的 bundled Python 路径执行同一条命令。

## 输出文件

脚本会为每个场景输出四类文件：

- `*_api_map.json`：结构化结果，便于继续加工。
- `*_api_map.md`：可直接阅读的模块接口清单。
- `*_api_doc_tool_input.txt`：给 `api_doc_tool/index.html` 导入或粘贴的中间文本。

如果带 `--append-combined`，还会额外维护：

- `all_api_map.md`
- `all_api_doc_tool_input.txt`

## 接口名回填

- `*_api_map.md` 和 `all_api_map.md` 中，每一行接口后都要追加 `接口名` 字段。
- 接口名不允许凭函数名、模块名或组件标题猜测，必须先回到 `src/api/...` 读取真实 `method + url`。
- 先把前端 URL 归一化：去掉 query、把 `${id}` 这类变量片段统一折叠成占位符、补齐缺失的前导 `/`。
- `src/api/jincai/apiServer.js` 中常见的 `` `${api.urlApi}lock/getLockList` `` 这类写法，要把开头的 `${api.urlApi}` 视为服务基础地址并剔除，再拿 `/lock/getLockList` 去匹配后端；不要把 `${api.urlApi}` 当成路径占位符。
- Markdown、`*_api_map.json` 和 `all_api_doc_tool_input.txt` 的展示 URL 也必须走 `display_api_url()` 清洗：去掉 `${api.urlApi}`、去掉 query 拼接、把 `${id}` 这类变量显示为 `{param}`，禁止把多行 JS 模板字符串原样输出。
- 再用归一化后的 `method + path` 到以下 controller 目录精确匹配 Spring Mapping：
  - `D:\Auto_Testing\Project_Purvar\HZZB\ei-parent\ei-service\src\main\java\com\purvar\petou\ei\controller`
  - `D:\Auto_Testing\Project_Purvar\HZZB\service\ei-parent\ei-service\src\main\java\com\purvar\petou\ei\controller`
  - `D:\Auto_Testing\Project_Purvar\HZZB\ezgo-uim\uim-service\src\main\java\com\purvar\uim\service\controller`
  - `D:\Auto_Testing\Project_Purvar\HZZB\service\ezgo-uim\uim-service\src\main\java\com\purvar\uim\service\controller`
- 后端项目目录可能有新旧两种布局：当前常见是 `HZZB\ei-parent`，旧布局是 `HZZB\service\ei-parent`。脚本必须同时兼容，不能因为目录切换导致 `@ApiOperation` 全部匹配失败。
- 命中后回填控制器方法上的 `@ApiOperation(value = "...")` 作为接口名。
- 只允许使用控制器里显式声明的 `@ApiOperation(value)`；如果没有匹配到接口名，直接过滤该接口，不输出到 Markdown 和 `all_api_doc_tool_input.txt`。
- `login` 场景是认证链路的例外：当前 HZZB 后端源码没有 UIM 登录服务目录，`/rsa`、`/user/login`、`/doLoginOA`、`/getLastUserInfo` 等端点允许使用 `LOGIN_INTERFACE_NAME_OVERRIDES` 中维护的固定名称兜底；能匹配到后端 `@ApiOperation(value)` 的接口仍优先使用后端接口名。
- 禁止在结果中保留 `未匹配到 ApiOperation`；这种记录说明后端接口名未确认，必须从生成结果中剔除。

## 前端 URL 后端匹配

- 判断接口是否匹配成功的核心标准是：前端 `src/api` 里定义的真实 `url`，经过归一化后，能在后端 controller 的 mapping 里找到对应路径。
- 归一化必须去掉 `${api.urlApi}` 这类服务基础地址、query 参数和 `${params.xxx}` 这类模板参数；例如 `` `${api.urlApi}lock/getLockList?fundId=${params.fundId}` `` 要拿 `/lock/getLockList` 去匹配后端。
- 页面组件扫描 `src/api` 调用时，既要识别 `@/api/...`，也要识别最终解析到 `src/api` 下的相对导入，例如 `../../../../api/ei-web/accountInfo`；相对导入落不到 `src/api` 时不能当接口来源。
- 优先使用 `method + path` 精确匹配；如果前端方法写法不统一或 method 缺失，只要后端该 path 唯一，也视为匹配成功。
- 匹配成功后仍然只使用后端 `@ApiOperation(value)` 回填接口名；没有后端接口名的记录不输出。
- 当页面调用链没有直接调用某个 API 方法，但前端 `src/api` 中确实存在该 URL 且后端能找到时，运行 `--scenario frontend-url-match` 做补充；补充结果不能再使用“前端URL后端匹配成功接口”这种总模块名。
- 所有模块都按同一套 frontend-url-match 补充规则处理，不能只针对某个模块写特例；后端 `@Api(tags)` 只用于判断接口属于哪个页面模块，不再作为最终一二级模块标题。
- 最终输出层级必须是 UI 业务层级：一级模块名取左侧菜单/页面业务归属，例如 `基金管理`、`项目管理`、`投前管理`、`投后管理`；二级模块名取页面里的 `Title/value-title`、`el-tab-pane label`、modalTitle 或组件业务文案，例如 `基金走访`、`所属企业预审会`、`关键人士锁定`。
- 基金详情、投前管理详情、投后管理详情都必须走二级模块名标准化映射，不能只处理基金详情。独立的 `frontend-url-match` 汇总也要同步应用同一批别名，避免总表残留旧标题。页面里 `Title/value-title`、`moduleList[...]`、tab、modalTitle 可能混用不同叫法，输出前用 `COMMON_DETAIL_MODULE_NAME_ALIASES` / `MODULE_NAME_ALIASES_BY_SCENARIO` 统一为用户确认的真实模块名，例如 `合伙人信息 -> 投资人信息`、`基金投委会/投委会 -> 基金投决会`、`已投子基金 -> 已投基金`、`股权项目/已投项目清单 -> 已投项目`、`人员委派 -> 委派人员管理`、`投资协议执行情况 -> 协议执行情况`、`投后表决事项 -> 投后事项`。
- 标准化必须在输出结果层统一执行：直接页面扫描、`frontend-url-match` 追加到基金详情/投前详情/投后详情的接口，都要经过 `normalize_result_module_names()`；如果多个原始标题映射到同一个真实二级模块，合并组件文件和接口，并按 `method + normalize_backend_path(url)` 在该二级模块内去重。
- `议案`、`会议`、`企业`、`接口`、`备份` 这类后端 tag/字段泛称不是页面二级模块名，禁止生成 `### 议案`、`### 会议`、`### 企业`、`### 接口`、`### 备份`；遇到 `@Api(tags="议案接口")`、`@Api(tags="企业")` 这类泛 tag 时，只能作为接口匹配线索，接口应回到真实页面模块，例如 `基金立项`、`所属企业预审会`、`资本投审会`、`基本信息`，无法定位则不补充输出。
- 对已确认归属的泛 tag 接口，用 `FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES` 按 `method + normalize_backend_path(url)` 指定回挂模块，并用 `FRONTEND_URL_ENDPOINT_CONTEXT_TERMS` 限定页面上下文，避免同一接口被挂到无关的同名模块。例如 `GET /entBaseInfo/entInfoByEntId/{enteId}` 是工商/企业基础信息查询，后端 tag 可能是 `企业`，但在基金/项目详情中必须回挂到 `基本信息`，不能新建 `企业` 模块。
- `FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES` 的优先级必须高于后端 controller tag 的直接匹配；已确认的 `method + path` 回挂规则命中时，先使用真实 UI 模块，再考虑后端 tag。否则像 `backfill/*` 这类接口会被旧 tag 误挂到 `决策备案`，而不是基金详情 `返投项目`。
- `FRONTEND_URL_ENDPOINT_CONTEXT_TERMS` 只用于缩小已确认目标模块的范围，不能作为否决目标模块的唯一条件；如果上下文词因为静态扫描不足未命中，也要优先回挂到 override 指定的真实 UI 模块，不能退回旧后端 tag。
- 已确认的补挂例子要保留在脚本规则里：`GET /epValueRpt/detail/{param}` 回挂 `定期报告`；`POST /backfill/list`、`POST /backfill/add`、`DELETE /backfill/delete/{param}`、`GET /backfill/detail/{param}` 回挂基金详情 `返投项目`。这些接口如果已经进入页面模块，最后的 `frontend-url-match` 汇总里要过滤掉。
- 操作名保持原逻辑，只能使用后端 controller 方法上的 `@ApiOperation(value)`；不能用函数名、模块名或 URL 猜操作名。
- `@Api(tags)` 中的“关键人事”在匹配时统一规范为“关键人士”。例如 `src/api/jincai/apiServer.js` 里的 `saveLockInfo`、`getLockList`、`lockInfoDetail` 会通过 `/lock/saveLockInfo`、`/lock/getLockList`、`/lock/lockInfoDetail` 匹配到 `BdTFundLockInfoController`，但最终应追加到对应页面一级模块下的 `关键人士锁定` 二级模块，而不是输出为后端 tag 标题。
- 运行 `--scenario all` 时，`frontend-url-match` 的补充接口要先追加到能定位到的页面已有模块里，尤其是 `基金详情`、`投前管理详情`、`投后管理详情`。页面模块里有对应模块就显示；追加完成后，最后的“前端URL后端匹配接口清单”只保留页面模块没有出现过的补漏接口，按 `method + normalize_backend_path(url)` 过滤掉已经在登录、基金、项目等页面模块出现过的接口，并在该汇总清单内部再按同一 key 去重。
- 合并到页面上级清单时，优先用 controller `@Api(tags)` 与页面二级模块名做兼容匹配；例如 `预审会接口` 定位到页面模块 `预审会` 后，最终二级模块名输出 `预审会`，不是 `预审会接口`。
- 如果页面里没有同名模块，但上级页面组件/上级模块的模板或脚本中出现了 controller `@Api(tags)` 去后缀后的业务文案，所有模块都要在该上级页面清单中新增对应 UI 二级模块，再把接口放进去。比如页面基本信息组件里出现“关键人士锁定”，就要在对应的基金/项目上级清单里新增 `关键人士锁定`；其他模块也同理，不能只留在最后的 frontend-url-match 汇总。泛模块名由 `GENERIC_FRONTEND_MODULE_NAMES` 维护，不能用于新建模块；泛模块接口只能通过 `FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES` 回挂到已有真实 UI 模块。
- 如果某个已确认业务模块只在子详情链路或独立补充清单中出现，但用户确认它也属于上级详情页，用 `FORCED_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE` 按 controller 模块名强制回挂到指定页面场景。例如 `关键人士锁定` 的 `/lock/saveLockInfo`、`/lock/getLockList`、`/lock/lockInfoDetail` 前端入口在子基金详情链路中，但基金详情也必须在 `基本信息` 后新增 `关键人士锁定` 二级模块并展示这些接口。
- 基金详情右侧菜单有一部分来自 `menuPermissionsDetailList` 的动态权限数据，不一定在前端源码里出现静态 `Title/value-title`。已确认后端 controller 存在的动态菜单模块，用 `BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE` 补回基金详情，例如 `基金附件备案 -> 申请材料`、`基金专家评审 -> 专家评审`、`基金社会公示 -> 社会公示`、`基金退出记录 -> 退出决策`。如果前端 `src/api` 已有同一个 `method + path`，补回页面时优先使用前端 API 记录，前端没有定义时才使用后端 controller 直补，并把 controller 文件作为来源。
- 基金详情最终二级模块必须按用户确认的 38 个真实菜单名输出，顺序由 `MODULE_ORDER_BY_SCENARIO["fund-detail"]` 固定：`基本信息`、`关键人士锁定`、`申请材料`、`账户信息`、`管理人信息`、`投资人信息`、`基金走访`、`基金立项`、`基金尽调`、`所属企业预审会`、`专家评审`、`社会公示`、`所属企业投决会`、`所属企业党组织会`、`所属企业总经办会`、`所属企业董事会`、`资本投审会`、`资本党委会`、`资本总经办会`、`资本董事会`、`决策备案`、`基金投决会`、`协议签订`、`基金出资`、`基金业绩`、`已投基金`、`已投项目`、`招商引资`、`返投项目`、`我方定期估值`、`委派人员管理`、`协议执行情况`、`投后事项`、`定期报告`、`投后管理报告`、`基金分配`、`退出决策`、`文件库`。基金详情生成后必须对这 38 个模块做缺失/多余比对。
- 基金详情里的会议类模块有些在前端复用同一套组件、只靠 `meetingType` 区分真实菜单。用 `MODULE_NAME_EXPANSIONS_BY_SCENARIO` 把 `董事会/总经办会` 展开为 `所属企业总经办会` 和 `所属企业董事会`；用 `MODULE_CLONES_BY_SCENARIO` 把同一套会议接口克隆到 `资本投审会`、`资本党委会`、`资本总经办会`、`资本董事会`。克隆只在基金详情内执行，不做跨二级模块去重。
- 基金详情启用 `MODULE_ALLOWLIST_BY_SCENARIO["fund-detail"]`，只保留上面 38 个真实菜单名；`内审会`、`决策`、`预审会`、`支委会`、`投审会`、`党组织`、`董事会/总经办会`、`市政府决策研究`、`市国资委备案` 这类旧标题或短标题不能作为基金详情最终二级模块输出。
- 项目管理也要同样处理到所有项目页面：`ProjectManage` 的两个 tab 统一输出为 `投前项目列表`、`投后项目列表`；`proj-detail` 和 `business-detail` 必须使用各自的 `MODULE_ORDER_BY_SCENARIO`、`MODULE_ALLOWLIST_BY_SCENARIO` 和场景别名，禁止后端 tag 或注释里的旧标题被 `frontend-url-match` 追加成二级模块。
- 投前项目标准模块合计 21 个，由 `ProjectManage` 的 `投前项目列表` 加 `proj-detail` 的 20 个详情模块组成，完整顺序为：`投前项目列表`、`基本信息`、`项目立项`、`项目尽调`、`所属企业预审会`、`专家评审`、`所属企业投决会`、`所属企业党组织会`、`所属企业总经办会`、`所属企业董事会`、`资本投审会`、`资本党委会`、`资本总经办会`、`资本战略委员`、`资本董事会`、`估值备案`、`决策备案`、`基金投决会`、`协议签订`、`项目出资`、`文件库`。生成文件仍按场景分段：`投前项目列表` 在 `ProjectManage` 段，后 20 个模块在 `proj-detail` 段。其中 `预审会/支委会/投审会/党组织/董事会/总经办会/资本战略委员会/市政府决策研究/市国资委备案/项目估值备案表` 要通过 `PROJECT_DETAIL_MODULE_NAME_ALIASES` 和 `MODULE_NAME_EXPANSIONS_BY_SCENARIO["proj-detail"]` 标准化；资本会议通过 `MODULE_CLONES_BY_SCENARIO["proj-detail"]` 从所属企业会议克隆，`估值备案` 这类只有后端 Controller、前端静态入口暂缺的动态菜单，用 `BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_NAME` 补回。
- 投后项目标准模块合计 16 个，由 `ProjectManage` 的 `投后项目列表` 加 `business-detail` 的 15 个详情模块组成，完整顺序为：`投后项目列表`、`企业基本信息`、`财务信息`、`项目走访`、`项目进展`、`后续融资管理`、`委派人员管理`、`投后表决事项`、`我方定期估值`、`定期报告`、`项目回收款`、`人才引进情况`、`盈利预测`、`投后管理报告`、`协议执行情况`、`文件库`。生成文件仍按场景分段：`投后项目列表` 在 `ProjectManage` 段，后 15 个模块在 `business-detail` 段。`基本信息/企业信息 -> 企业基本信息`、`财务情况 -> 财务信息`、`里程碑事件 -> 项目进展`、`后续融资情况 -> 后续融资管理`、`投后事项 -> 投后表决事项` 等别名放在 `BUSINESS_DETAIL_MODULE_NAME_ALIASES`；`项目列表`、`基金分配`、`会议纪要`、`现金流`、`投后国资备案`、`分析报告`、`人事信息`、`集团相关决策`、`股权变动台账`、`风险评级`、`项目估值`、`投后合同管理`、`退出执行` 等旧标题/非本次确认模块不能作为投后详情最终二级模块。
- `frontend-url-match` 做页面补充时，`component_module_text()` 必须剔除 HTML/JS 注释再提取匹配词；注释里的历史模块名、示例文案、已禁用代码不能触发接口补回页面模块。
- `--scenario all` 默认不包含 `tzzjj-detail`，因为“子基金详情接口清单”不需要进入总清单；默认包含登录、新增基金、基金详情、项目入口/投前/投后页面以及 `frontend-url-match`，用于避免只看页面直接调用链时漏掉前端 API 文件中已经存在、后端也能匹配的接口。
- 后端 `@RequestMapping` 如果没有显式 `method = RequestMethod.POST`，但 `@ApiOperation(httpMethod = "POST")` 写了请求方式，解析时要用 `httpMethod`，不能一律默认 GET；否则后端直补和前端匹配都会出现请求方式错误。
- 代码实现入口是 `collect_project_api_endpoints()`、`collect_controller_api_routes()`、`build_frontend_url_match_modules()`、`build_module_assignment_contexts()`、`find_endpoint_override_contexts()`、`forced_page_module_targets()`、`append_backend_only_page_modules()`、`frontend_url_page_module_name()`、`normalize_result_module_names()`、`standardize_module_names()`、`resolve_interface_name()`、`resolve_module_name()`、`extract_controller_api_tag()`、`extract_api_operation_http_method()` 和 `normalize_backend_path()`。
## 模块子组件下钻

- 每个模块不能只统计入口组件本身，还要继续识别该组件模板中真实使用的本地子组件。
- 解析 Vue 模板时必须取顶层 `<template>` 的完整内容，不能在内层 `<template slot-scope>` / `<template v-slot>` 的第一个 `</template>` 处截断。
- 下钻范围只允许 `src/views` 下的业务组件；`@/components`、`@/founderComponent` 等通用组件库不进入模块接口统计。
- 子组件继续按同一规则递归下钻，直到没有新的本地业务组件为止；已处理过的组件按路径去重，避免循环引用。
- 递归下钻必须守住当前模块的业务目录边界：`expand_component_dependencies()` 会基于入口组件计算 `component_business_root()`，只继续进入同一业务根目录下的子组件。像 `基金出资` 的 `Contributions/components/update.vue` 可以下钻 `Contributions/components/Select.vue`，但不能把 `fundPlat/reinvestProj`、`mujijin/investmentAgreement`、`projPart/reinvestment` 这类返投/协议签订跨业务弹窗并入 `基金出资`。
- 这样可以覆盖“列表页只 import 列表/删除，新增、编辑、详情接口写在本地弹窗组件里”的场景，例如 `基金走访` 的 `components/update.vue` 中的 `trackAdd`、`trackUpdate`、`trackDetail`。
- 代码实现入口是 `expand_component_dependencies()`、`component_business_root()` 和 `path_is_under_any_root()`；这些函数已加注释，说明为什么要下钻，以及为什么要阻止跨业务目录污染当前模块。

## 接口输出顺序

- 生成 Markdown 时必须保持源码顺序，不允许按接口名、URL、请求方法做字母排序。
- 生成后必须做全模块巡检：扫描 `all_api_map.md` 里的 `^### 企业$`、`^### 接口$`、`^### 备份$`、`^### 议案$`、`^### 会议$`，这些后端泛模块名不允许作为最终二级模块输出；如果出现，先通过 `FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES` 回挂到真实模块，或确认无页面归属后过滤补充输出。
- `--scenario all` 的场景/模块块顺序必须和本 skill 的方法顺序一致：`登录`、`新增基金`、`基金详情`、`PreProject`、`ProjectManage`、`projDetail`、`businessDetail`、`frontend-url-match`。`tzzjjDetail` 只允许在明确需要排查子基金详情时单独运行，不进入默认总清单。
- 使用 `--append-combined` 更新 `all_api_map.md` 时，不能只在原位置替换同名块；必须按上面的 skill 方法顺序重建已生成场景块，避免旧总表位置残留导致顺序错误。
- 一级模块按页面业务归属输出，二级模块按页面 `Title/value-title`、tab 或组件业务标签输出；例如 `基金管理` 是一级模块，`所属企业预审会` 是二级模块，接口操作名仍按后端 `@ApiOperation(value)` 输出。
- `all_api_doc_tool_input.txt` 的本次生成行不要对页面业务模块做全局去重；同一接口如果在基金详情/投前管理详情/投后管理详情中分别命中对应模块，要按所在页面模块分别输出。但最后的 `frontend-url-match` 汇总只做补漏，已经存在于页面模块的同一 `method + path` 不再重复输出。
- 同一个二级模块内要按 `method + normalize_backend_path(url)` 去重，保留源码顺序最靠前的一条；`all_api_doc_tool_input.txt` 还要按 `一级模块 + 二级模块 + method + path` 去重，因为工具最终会把相同一级/二级模块合到一起。例如同一模块里同时存在 `fundInfoSubList` 和 `fundInfosubList` 指向 `POST /fundInfo/subList`，只输出第一条。
- 模块内组件先按入口组件出现顺序输出，再按模板中真实使用的本地 `src/views` 子组件出现顺序递归输出。
- 同一个组件里识别到多个 `@/api` 接口时，先保持 API 文件 import 的出现顺序；如果多个接口来自同一个 API 文件，则按 `src/api/...` 中函数定义行号 `api_line` 升序输出。
- 该排序规则用于避免 `import { trackAdd, trackDetail, trackUpdate }` 这类花括号顺序打乱源码定义顺序；例如 `src/api/mujijin/index.js` 中 `trackAdd`、`trackUpdate`、`trackDetail` 应按 341、350、359 行输出。
- 代码实现入口是 `collect_component_endpoints()`；函数内注释说明了“同一 API 文件内按源码定义行号排序”的原因。

## 默认对象导出接口

- `src/api` 里既有 `export function xxx()` / `export const xxx = () => {}`，也有 `export default { xxx(params) { return request(...) } }`。三种写法都必须识别。
- 解析 `export default { ... }` 时，按对象方法名建立接口映射，例如 `saveLockInfo(params) { ... }`、`getLockList(params) { ... }`、`lockInfoDetail(params) { ... }`。
- 读取请求方法时同时兼容 `method: 'GET'` 和项目里常见的 `methods: 'Get'`，统一转成大写后再匹配后端 controller。
- 组件里如果是默认导入，例如 `import request from '@/api/jincai/fundPlat/apiServer'`，不能用 `default` 直接找接口；必须扫描去掉 import 和注释后的业务代码，收集真实调用的 `request.xxx(` 方法名，再回到对应 API 文件查 `xxx`。
- 默认对象导入仍然要遵守“真实调用才输出”和“必须匹配到 `@ApiOperation(value)` 才输出”两条规则。只在 `src/api` 中存在、但页面没有调用或后端没有接口名的接口，不进入最终 Markdown。
- 代码实现入口是 `build_api_function_map()`、`iter_export_default_object_methods()`、`collect_default_import_method_calls()` 和 `collect_component_endpoints()`。

## 接口归属过滤

- 不能只要组件里 `import { ... } from '@/api/...'` 就输出；必须继续检查 `<script>` 中去掉 import 语句后的真实业务代码。
- 如果某个 API 函数只出现在 import 花括号里，后续没有调用、传参绑定或作为请求源引用，视为历史遗留 import，不纳入接口清单。
- 同一规则适用于所有模块，避免 `基金走访` 这类页面把未使用的历史遗留 import 误抓进来。
- 只要接口在源码中真实调用或真实引用，默认按有用接口保留；不要按“主流程/辅助接口”主观过滤。基础信息、表单预填、下拉选项、会议选择、初始化数据和详情回显都会影响新增/编辑/删除冒烟测试的数据准备，必须保留在对应二级模块中。
- `is_module_auxiliary_endpoint()` 保留为兼容入口，但当前固定返回 `False`，表示模块级辅助接口全部放开；后续不要再新增 `MEETING_MODULE_AUXILIARY_ENDPOINTS`、`PROJECT_APP_MODULE_AUXILIARY_ENDPOINTS` 或 `MODULE_AUXILIARY_ENDPOINTS_BY_MODULE` 这类辅助接口隐藏表。
- 如果某个接口真实调用但在冒烟测试中只用于准备数据，测试脚本里可以把它放到 fixture、setup 或 Allure step，不要因为它是辅助接口就从 Markdown 清单里删除。
- 用户已确认无用、废弃或容易误导的接口，才加入脚本顶部 `USELESS_BUSINESS_ENDPOINTS`，所有场景统一过滤。
- 仅过滤明确无业务意义的技术端点，例如路径段为 `health`、`ping`、`test`、`mock`、`actuator`、`internal`、`debug` 的接口。
- 基金删除接口固定保留 `DELETE /fundInfo/deleteInfo/{fundId}`；`DELETE /fundInfo/delete` 是旧的“删除基金信息”接口，容易和真正删除基金混淆，已加入 `USELESS_BUSINESS_ENDPOINTS`，不输出到 Markdown 和 `all_api_doc_tool_input.txt`。
- 代码实现入口是 `collect_used_api_import_names()`、`is_explicit_useless_endpoint()` 和 `is_module_auxiliary_endpoint()`；前者过滤“只 import 未使用”，第二个过滤技术/废弃端点，第三个只保留兼容语义、不再过滤业务辅助接口。

## 场景说明

### 1. 登录

固定链路：

1. 从 `src/api/user.js` 读取登录相关 API 定义：`getRsa`、`login`、`getPassport`、`getFileUrlById`、`getAction`、`logout`、`checkLoginOa`、`getLinkById`。
2. 从 `src/store/modules/user.js` 读取登录、用户信息、按钮权限、流程配置、退出登录的真实调用来源。
3. 从 `src/permission.js` 读取 OA 单点登录和短链跳转的真实调用来源。
4. 从 `src/api/ei-web/common.js` 读取 `getUserButtonPermissions`、`getBtns`。
5. 输出一级模块固定为 `登录`，二级模块固定为 `登录`，并在 `--scenario all` 中放在最上面。
6. 登录场景默认输出“完整登录模块接口清单”，不要按“账号密码登录最小冒烟”过滤；`/rsa`、`/user/login`、`/doLoginOA`、`/oapush/getLinkById`、`/getLastUserInfo`、`/attach/getFileUrlById`、`/service/getUserFuncPerm`、`/proj/getUserButtonPermissions`、`/process/configuration`、`/user/logout` 都要保留。
7. UIM 登录服务源码不在当前 HZZB checkout 时，用 `LOGIN_INTERFACE_NAME_OVERRIDES` 给 `/rsa`、`/user/login`、`/doLoginOA`、`/getLastUserInfo` 等端点补固定接口名；其他场景仍保持“无 `@ApiOperation(value)` 不输出”的规则。
8. `getAction(url)` 是动态 URL，登录初始化里真实使用的是 `/service/getUserFuncPerm`，脚本用 `LOGIN_DYNAMIC_ENDPOINT_OVERRIDES` 固定为 `GET /service/getUserFuncPerm?serviceId=${funcPermId}&appId=${appId}`。

代码实现入口：`analyze_login()`、`add_login_interface()`、`login_interface_name()`、`find_api_function_line()`。

### 2. 新增基金

固定链路：

1. 从 `src/router` 找 `FundManage`
2. 进入 `fundPlat/mujijin/entryPage.vue`
3. 只取模板里实际启用的 `holdFund`
4. 在 `holdFund` 中定位 `AddDialog`
5. 再额外下钻 `AddDialog` 直接引用的一层本地表单组件
6. 只统计这些文件里直接 `import { ... } from '@/api/...'` 的接口

### 3. 基金详情

固定链路：

1. 进入 `src/views/fundPlat/dueDiligence/index.vue`
2. 提取未注释的 `import` 组件，只保留 `src/views/fundPlat` 下的页面组件
3. 在模板里读取 `Title` 的 `value-title` 作为上级定位线索
4. 把上级定位线索和其下实际出现的组件标签映射起来；最终一级模块取页面业务归属，二级模块取页面标题/tab/组件业务文案。
5. 跳过注释块、`v-if="false"` 块和非 `fundPlat` 组件
6. 只统计组件文件里直接 `import` 的 `@/api` 接口

### 4. PreProject

固定链路：

1. 从 `src/router` 找 `PreProject`
2. 进入 `src/views/ResourcePool/index.vue`
3. 取页面模板里实际启用、且位于 `src/views` 下的直接 import 组件
4. 页面本身如果直接 import 了 `@/api`，也一并纳入
5. 页面没有 `Title/value-title` 时，路由键 `PreProject` 作为二级模块兜底；一级模块归到项目管理。

### 5. ProjectManage

固定链路：

1. 从 `src/router` 找 `ProjectManage`
2. 进入 `src/views/projPart/projList/tab.vue`
3. 读取 `el-tab-pane` 的 `label`
4. 用 `activeName === 'xxx'` 对应关系找到组件属于哪个上级 tab；tab label 就是最终二级模块名。
5. 默认只统计 tab 对应页面组件里直接 import 的 `@/api` 接口

### 6. projDetail

固定链路：

1. 从 `src/router` 找 `/projDetail`
2. 进入实际页面 `src/views/projPart/projDetail/index.vue`
3. 读取页面模板中的 `Title/value-title` 作为上级定位线索
4. 把每个 title 下实际启用的 `src/views` 组件归并成上级范围；title 就是最终二级模块名。
5. 跳过注释块和 `v-if="false"` 块
6. 只统计组件文件里直接 import 的 `@/api` 接口

### 7. businessDetail

固定链路：

1. 从 `src/router` 找 `/businessDetail`
2. 进入实际页面 `src/views/businessView/index.vue`
3. 读取页面模板中的 `Title/value-title` 作为上级定位线索
4. 把每个 title 下实际启用的 `src/views` 组件归并成上级范围；title 就是最终二级模块名。
5. 跳过注释块和 `v-if="false"` 块
6. 只统计组件文件里直接 import 的 `@/api` 接口

### 8. tzzjjDetail

> 独立调试场景：子基金详情接口清单默认不需要进入 `--scenario all` / `all_api_map.md`，只有用户明确要求排查子基金详情时才单独运行 `--scenario tzzjj-detail`。

固定链路：
1. 从 `src/router` 找 `/tzzjjDetail`
2. 进入实际页面 `src/views/fundPlat/tzzjjDetail/index.vue`
3. 读取页面模板中的 `Title/value-title` 作为上级定位线索
4. 把每个 title 下实际启用的 `src/views` 组件归并成上级范围；title 就是最终二级模块名。
5. 弹窗组件如果通过 `modalTitle === '编辑基本信息'` 这类条件挂载，要回挂到对应 title 上级范围
6. 模块内接口仍按真实页面调用链输出，接口成功标准仍是前端 URL 能匹配后端 controller

### 9. frontend-url-match

固定链路：
1. 扫描 `src/api` 下所有 `.js` / `.ts` API 文件
2. 识别 `export function`、`export const`、`export default { xxx() {} }` 三类接口定义
3. 读取每个接口真实 `method` 和 `url`
4. 对 URL 做归一化后匹配后端 controller mapping
5. 先从匹配到的后端 controller 读取类级 `@Api(tags=...)` 作为定位线索；最终输出不按 tag 重新分组。
6. 同时尝试把补充接口追加到已有页面上级清单中：controller tag 和页面二级模块名兼容时定位到该二级模块；不兼容时，如果上级页面组件文本里出现该 tag 去后缀后的业务文案，则在该上级页面清单中新增对应 UI 二级模块后追加接口。
7. 追加范围包含基金详情、投前管理详情、投后管理详情等 `--scenario all` 中已生成的页面结果；同一接口在基金和项目不同上级页面中命中时，页面模块内各自保留，但最后的 frontend-url-match 汇总只保留页面模块没有出现过的补漏接口，并在汇总内部按 `method + path` 去重。
8. 匹配到后端并能回填 `@ApiOperation(value)` 的接口，禁止使用“前端URL后端匹配成功接口”作为模块名
9. 无法从后端 tag 或页面上下文定位二级模块名的补充接口先不输出到页面模块；如需保留在 frontend-url-match 汇总中，也要去掉后端 tag 的“接口/表接口”等后缀，避免把后端 controller 名当 UI 模块名
10. `GENERIC_FRONTEND_MODULE_NAMES` 中的泛称不能出现在输出模块名中；例如 `议案接口` 不能生成 `### 议案`，也不能因为组件里有“议案名称”就把接口追加到 `议案`。

## 关于 api_doc_tool

优先工具：

- `file:///D:/Auto_Testing/ai_skill_lib/API/api_doc_tool/index.html`

当前推荐顺序：

1. 先运行脚本，拿到 `*_api_map.md` 或 `all_api_map.md`
2. 打开本地工具页面
3. 选择 Markdown 输入模式
4. 导入或粘贴 Markdown
5. 再生成最终的接口文档

## 校验口径

- 不要把注释掉的 import 当成有效组件。
- 不要把 `@/components`、`@/founderComponent` 这类通用组件混进模块接口统计。
- 不要凭接口函数名猜 URL，必须回到 `src/api/...` 读取真实 `method` 和 `url`。
- 不要凭接口函数名、模块名、组件标题补接口名，接口名只能来自后端 controller 的 `@ApiOperation(value)`。
- 不要输出未匹配到接口名的记录；只保留成功匹配到 `@ApiOperation(value)` 的接口。
- 不要把后端泛 tag 当二级模块，例如 `议案接口`、`会议接口`；这些要么归入页面真实 Title 模块，要么过滤掉补充输出。
- 不要只抓入口组件；模块内模板真实使用的 `src/views` 本地子组件也要递归抓取，尤其是新增、编辑、详情弹窗组件。
- 不要用第一个 `</template>` 截断 Vue 模板；必须保留顶层模板的完整内容，否则后半段弹窗组件会漏抓。
- 不要对接口做字母排序；组件和模块按页面源码出现顺序，同一 API 文件内按接口函数定义行号输出。
- 不要把只 import 未使用的 API 输出到模块接口；但源码真实调用的当前用户、字典、备份、OA 流程、打印详情等接口都要保留。
- 直接页面调用链扫描和 `frontend-url-match` 补充都要在同一个二级模块内按 `method + 归一化 path` 去重；页面业务模块之间不要做全局去重，但最后的 `frontend-url-match` 汇总是补漏清单，必须过滤掉已在页面模块出现过的同一接口，并在汇总内部按 `method + path` 去重。
- 如果某个模块没有识别到直接接口，就明确写“未在对应组件文件中识别到直接 import 的 `@/api` 接口”。
