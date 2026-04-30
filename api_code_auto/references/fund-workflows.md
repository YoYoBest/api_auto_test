# 前端页面接口反查默认路径

## 默认项目路径

- 前端项目根目录：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view`
- router 目录：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view\src\router`
- 基金详情页：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view\src\views\fundPlat\dueDiligence\index.vue`
- 投前详情页：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view\src\views\projPart\projDetail\index.vue`
- 投后详情页：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view\src\views\businessView\index.vue`
- PreProject 页面：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view\src\views\ResourcePool\index.vue`
- ProjectManage 页面：`D:\Auto_Testing\Project_Purvar\HZZB\ei-view\src\views\projPart\projList\tab.vue`

## 默认工具路径

- Markdown 整理工具：`file:///D:/Auto_Testing/ai_skill_lib/API/api_doc_tool/index.html`
- 推荐中间输出目录：`D:\Auto_Testing\ai_skill_lib\.tmp\fund_api_docs`

## 脚本输出说明

`scripts/extract_frontend_page_apis.py` 会输出：

- `*_api_map.json`
- `*_api_map.md`
- `*_api_doc_tool_input.txt`

如果使用 `--append-combined`，还会维护：

- `all_api_map.md`
- `all_api_doc_tool_input.txt`

## 追加汇总规则

- `all_api_map.md` 使用本次生成的场景块重建；如果总表里已经存在旧场景块，不再保留旧块。
- 同名场景必须更新，不能跳过；这样可以保证总表同步最新接口识别结果和源码顺序。
- `all_api_doc_tool_input.txt` 按本次生成结果的源码顺序重建；旧接口行不要追加保留，避免旧模块名残留。
- 页面业务模块之间不做全局去重；但同一个最终二级模块内必须按 `一级模块 + 二级模块 + method + 归一化 path` 去重，保留源码顺序最靠前的一条。最后的 `frontend-url-match` 是补漏清单，必须过滤掉已在登录、基金、项目等页面模块出现过的同一 `method + 归一化 path`，并在该汇总内部按同一 key 去重。

## 模块名回填规则

- 最终模块名按 UI 业务层级输出，不按后端 controller tag 重分组。
- 一级模块名取左侧菜单/页面业务归属，例如 `基金管理`、`项目管理`、`投前管理`、`投后管理`。
- 二级模块名取页面里的 `Title/value-title`、`el-tab-pane label`、modalTitle 或组件业务文案，例如 `基金走访`、`所属企业预审会`、`关键人士锁定`。
- 基金详情、投前管理详情、投后管理详情都必须走二级模块名标准化映射，不能只处理基金详情。独立的 `frontend-url-match` 汇总也要同步应用同一批别名，避免总表残留旧标题。页面里 `Title/value-title`、`moduleList[...]`、tab、modalTitle 可能混用不同叫法，输出前用 `COMMON_DETAIL_MODULE_NAME_ALIASES` / `MODULE_NAME_ALIASES_BY_SCENARIO` 统一为用户确认的真实模块名，例如 `合伙人信息 -> 投资人信息`、`基金投委会/投委会 -> 基金投决会`、`已投子基金 -> 已投基金`、`股权项目/已投项目清单 -> 已投项目`、`人员委派 -> 委派人员管理`、`投资协议执行情况 -> 协议执行情况`、`投后表决事项 -> 投后事项`。
- 标准化在结果层执行：直接页面扫描和 `frontend-url-match` 追加到基金详情/投前详情/投后详情的接口都要经过 `normalize_result_module_names()`；多个原始标题映射到同一个真实二级模块时，合并组件文件和接口，并按 `method + normalize_backend_path(url)` 在该模块内去重。
- 后端 controller 类级 `@Api(tags=...)` 只用于接口匹配和补充定位；如果需要在补充清单中兜底展示，必须去掉“接口/表接口/相关接口/数据表接口”等后缀，不能把 `基金基本信息表接口` 直接作为最终 UI 模块名。
- `GENERIC_FRONTEND_MODULE_NAMES` 里的泛称不能作为二级模块名，例如 `议案接口` 不能生成 `### 议案`，`企业` 不能生成 `### 企业`，`接口` 不能生成 `### 接口`；这类接口只能归入真实 UI 模块，如 `基金立项`、`基本信息`，否则不补充输出。
- 泛模块接口如果已确认归属，用 `FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES` 按 `method + normalize_backend_path(url)` 指定回挂模块，并用 `FRONTEND_URL_ENDPOINT_CONTEXT_TERMS` 限定页面上下文。例如 `GET /entBaseInfo/entInfoByEntId/{enteId}` 在基金/项目详情中回挂到 `基本信息`，不能单独输出 `企业`。
- `FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES` 命中时必须优先于 controller tag 的直接匹配；后端 tag 只能做兜底定位，不能覆盖已确认的真实 UI 模块。
- `FRONTEND_URL_ENDPOINT_CONTEXT_TERMS` 只是对 override 目标模块做范围收窄；目标模块存在但上下文词未命中时，仍应回挂到 override 指定的真实 UI 模块，避免退回旧后端 tag。
- 页面组件的 API 来源既支持 `@/api/...`，也支持解析后落到 `src/api` 的相对导入，例如 `../../../../api/ei-web/accountInfo`；否则账户信息等模块会漏掉真实调用。
- 已确认的补挂规则：`GET /epValueRpt/detail/{param}` 回挂 `定期报告`；`POST /backfill/list`、`POST /backfill/add`、`DELETE /backfill/delete/{param}`、`GET /backfill/detail/{param}` 回挂基金详情 `返投项目`。这些接口进入页面模块后，不再保留到最后的 `frontend-url-match` 补漏汇总。
- 如果某个已确认业务模块只在子详情链路或独立补充清单中出现，但用户确认它也属于上级详情页，用 `FORCED_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE` 按 controller 模块名强制回挂到指定页面场景。例如 `关键人士锁定` 的 `/lock/saveLockInfo`、`/lock/getLockList`、`/lock/lockInfoDetail` 前端入口在子基金详情链路中，但基金详情也必须在 `基本信息` 后新增 `关键人士锁定` 二级模块并展示这些接口。
- 基金详情最终二级模块固定为用户确认的 38 个模块，并由 `MODULE_ORDER_BY_SCENARIO["fund-detail"]` / `MODULE_ALLOWLIST_BY_SCENARIO["fund-detail"]` 同时控制顺序和白名单：`基本信息`、`关键人士锁定`、`申请材料`、`账户信息`、`管理人信息`、`投资人信息`、`基金走访`、`基金立项`、`基金尽调`、`所属企业预审会`、`专家评审`、`社会公示`、`所属企业投决会`、`所属企业党组织会`、`所属企业总经办会`、`所属企业董事会`、`资本投审会`、`资本党委会`、`资本总经办会`、`资本董事会`、`决策备案`、`基金投决会`、`协议签订`、`基金出资`、`基金业绩`、`已投基金`、`已投项目`、`招商引资`、`返投项目`、`我方定期估值`、`委派人员管理`、`协议执行情况`、`投后事项`、`定期报告`、`投后管理报告`、`基金分配`、`退出决策`、`文件库`。
- 项目管理相关页面也要做真实模块名收敛：`ProjectManage` 的两个 tab 输出为 `投前项目列表`、`投后项目列表`；项目投前标准模块合计 21 个，完整顺序为 `投前项目列表`、`基本信息`、`项目立项`、`项目尽调`、`所属企业预审会`、`专家评审`、`所属企业投决会`、`所属企业党组织会`、`所属企业总经办会`、`所属企业董事会`、`资本投审会`、`资本党委会`、`资本总经办会`、`资本战略委员`、`资本董事会`、`估值备案`、`决策备案`、`基金投决会`、`协议签订`、`项目出资`、`文件库`，其中 `投前项目列表` 在 `ProjectManage` 段，后 20 个详情模块由 `proj-detail` 固定；项目投后标准模块合计 16 个，完整顺序为 `投后项目列表`、`企业基本信息`、`财务信息`、`项目走访`、`项目进展`、`后续融资管理`、`委派人员管理`、`投后表决事项`、`我方定期估值`、`定期报告`、`项目回收款`、`人才引进情况`、`盈利预测`、`投后管理报告`、`协议执行情况`、`文件库`，其中 `投后项目列表` 在 `ProjectManage` 段，后 15 个详情模块由 `business-detail` 的 `BUSINESS_DETAIL_MODULE_NAME_ALIASES`、`MODULE_ORDER_BY_SCENARIO["business-detail"]` 和 `MODULE_ALLOWLIST_BY_SCENARIO["business-detail"]` 固定。
- 投前详情里 `预审会/支委会/投审会/党组织/董事会/总经办会/资本战略委员会/市政府决策研究/市国资委备案/项目估值备案表` 是源码短标题、旧标题或后端表名，输出必须标准化为 `所属企业预审会`、`专家评审`、`所属企业投决会`、`所属企业党组织会`、`所属企业总经办会`、`所属企业董事会`、`资本战略委员`、`决策备案`、`估值备案`，并克隆出 `资本投审会`、`资本党委会`、`资本总经办会`、`资本战略委员`、`资本董事会`。如果动态菜单只有后端 Controller、前端静态入口暂缺，用 `BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_NAME` 按 Controller 类名补回。
- 投后详情只保留用户确认的真实模块，顺序固定为 `企业基本信息`、`财务信息`、`项目走访`、`项目进展`、`后续融资管理`、`委派人员管理`、`投后表决事项`、`我方定期估值`、`定期报告`、`项目回收款`、`人才引进情况`、`盈利预测`、`投后管理报告`、`协议执行情况`、`文件库`。源码里的 `里程碑事件` 是 `项目进展` 的旧标题/子标题，应通过 `BUSINESS_DETAIL_MODULE_NAME_ALIASES` 合并到 `项目进展`；`项目列表`、`基金分配`、`会议纪要`、`现金流`、`投后国资备案`、`分析报告`、`人事信息`、`集团相关决策`、`股权变动台账`、`风险评级`、`项目估值`、`投后合同管理`、`退出执行` 这类旧标题/非本次确认模块不能新建为投后详情二级模块；已在真实模块内直接调用的辅助接口仍保留。
- `component_module_text()` 给 `frontend-url-match` 做页面归属判断时，必须先剔除 HTML 注释和 JS 注释，再抽取中文匹配词，避免注释里的旧菜单名把接口补到错误模块。
- `frontend-url-match` 追加到页面模块后，独立的“前端URL后端匹配接口清单”只保留未能进入页面模块的补漏接口，避免同一接口在基金/项目页面和最后汇总中重复出现。

## 接口名回填

- `scripts/extract_frontend_page_apis.py` 生成 `*_api_map.md` / `all_api_map.md` 时，会在每一行接口后追加 `接口名`。
- 接口名来源固定为后端 controller 方法上的 `@ApiOperation(value = "...")`，不允许基于函数名或模块名猜测。
- 匹配时先把前端接口的 `method + url` 归一化，再到以下目录按 Spring Mapping 精确匹配：
  - `D:\Auto_Testing\Project_Purvar\HZZB\service\ei-parent\ei-service\src\main\java\com\purvar\petou\ei\controller`
  - `D:\Auto_Testing\Project_Purvar\HZZB\service\ezgo-uim\uim-service\src\main\java\com\purvar\uim\service\controller`
- Markdown、`*_api_map.json` 和 `all_api_doc_tool_input.txt` 只展示清洗后的路径：`${api.urlApi}` 视为服务基础地址并剔除，query 拼接不展示，模板变量统一显示为 `{param}`。
- 如果没有命中 `@ApiOperation(value)`，该接口直接过滤，不输出到 Markdown 和 `all_api_doc_tool_input.txt`。
- `login` 场景是认证链路例外：当前 HZZB checkout 没有 UIM 登录服务源码时，`/rsa`、`/user/login`、`/doLoginOA`、`/getLastUserInfo` 等登录端点用脚本里的 `LOGIN_INTERFACE_NAME_OVERRIDES` 固定命名；其他页面场景仍按未命中 `@ApiOperation(value)` 就过滤处理。
- 结果中禁止保留 `未匹配到 ApiOperation`，只保留接口名已确认的记录。

## 模块子组件下钻

- 统计模块接口时，先从模块入口组件开始，再递归读取模板中真实使用的本地 `src/views` 子组件。
- Vue 模板必须按顶层 `<template>` 完整解析；不能被内层 `<template slot-scope>` / `<template v-slot>` 截断。
- 新增、编辑、详情弹窗常放在页面本地组件中；这些子组件里的 `@/api` import 必须归入当前模块。
- 通用组件库不下钻：`@/components`、`@/founderComponent` 等不作为业务模块接口来源。
- 递归下钻必须守住当前模块业务目录边界：`expand_component_dependencies()` 通过 `component_business_root()` 限制子组件仍在入口组件所属业务根目录内，避免 `基金出资` 这类页面把返投认定、协议签订等跨业务弹窗接口误并入当前模块。
- 典型例子：`基金走访` 入口组件只直接 import `trackList`、`trackDel`，但 `components/update.vue` 里 import 了 `trackAdd`、`trackUpdate`、`trackDetail`，这些也要输出到 `基金走访` 模块。

## 接口输出顺序

- Markdown 输出必须保持源码顺序，不按接口名、URL、请求方法做字母排序。
- 模块顺序按页面源码/API 源码中发现的 UI 模块顺序；模块名取页面业务标题，不取后端 tag 原文。
- 模块内组件顺序按入口组件出现顺序，再递归追加模板中真实使用的本地 `src/views` 子组件顺序。
- 同一组件内接口先按 API 文件 import 出现顺序；同一个 API 文件内再按 `src/api/...` 函数定义行号 `api_line` 升序。
- 同一个二级模块内如果多个函数指向相同 `method + path`，只输出最先识别到的一条；`all_api_doc_tool_input.txt` 按 `一级模块 + 二级模块 + method + path` 执行同样规则，同一接口出现在不同二级模块或不同一级模块时仍分别保留。
- 典型例子：`import { trackAdd, trackDetail, trackUpdate }` 不能直接按花括号顺序输出；应按 `src/api/mujijin/index.js` 中 `trackAdd`、`trackUpdate`、`trackDetail` 的定义行号输出。
- 生成后必须巡检所有模块名，确认 `企业`、`接口`、`备份`、`议案`、`会议` 等泛后端模块没有作为 `###` 二级标题残留。
- 代码实现入口是 `collect_component_endpoints()`，函数内已注释排序原因。

## 接口归属过滤

- 组件里直接 `import` 的 `@/api` 接口，必须在去掉 import 语句后的 `<script>` 业务代码中再次出现，才允许输出。
- 只出现在 import 花括号里的 API 视为历史遗留 import，不纳入接口清单。
- 该规则对所有模块生效，避免 `基金走访` 把未使用的历史遗留 import 误抓进来。
- 只要接口在源码中真实调用或真实引用，默认按有用接口保留；不要按“主流程/辅助接口”主观过滤。基础信息、表单预填、下拉选项、会议选择、初始化数据和详情回显都会影响新增/编辑/删除冒烟测试的数据准备，必须保留在对应二级模块中。
- `is_module_auxiliary_endpoint()` 保留为兼容入口，但当前固定返回 `False`，表示模块级辅助接口全部放开；后续不要再新增会议、立项、基金出资等辅助接口隐藏表。
- 如果某个接口真实调用但在冒烟测试中只用于准备数据，测试脚本里可以把它放到 fixture、setup 或 Allure step，不要因为它是辅助接口就从 Markdown 清单里删除。
- 用户已确认无用、废弃或容易误导的接口，才加入 `USELESS_BUSINESS_ENDPOINTS`，由所有场景统一过滤。
- 仅过滤明确无业务意义的技术端点，例如路径段为 `health`、`ping`、`test`、`mock`、`actuator`、`internal`、`debug` 的接口。
- 基金删除接口保留 `DELETE /fundInfo/deleteInfo/{fundId}`；旧的 `DELETE /fundInfo/delete` 不输出。
- 代码实现入口是 `collect_used_api_import_names()`、`is_explicit_useless_endpoint()` 和 `is_module_auxiliary_endpoint()`。

## 当前支持场景

- `login`
- `add-fund`
- `fund-detail`
- `pre-project`
- `project-manage`
- `proj-detail`
- `business-detail`
- `project-pages`
- `all`

`--scenario all` 从 `login` 开始输出，并且不包含 `tzzjj-detail`；子基金详情接口清单默认不需要进入 `all_api_map.md`，只有用户明确要求排查子基金详情时才单独运行 `--scenario tzzjj-detail`。
