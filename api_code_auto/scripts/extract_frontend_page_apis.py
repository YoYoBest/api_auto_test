#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from collections import OrderedDict
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path
from typing import Iterable


# 兼容项目里常见的编码格式，优先尝试 UTF-8，再回退到国标编码。
TEXT_ENCODINGS = ("utf-8", "utf-8-sig", "gbk", "cp936", "latin-1")
SOURCE_EXTENSIONS = (".vue", ".js", ".ts", ".jsx", ".tsx")
API_EXTENSIONS = (".js", ".ts")
SCENARIO_CHOICES = (
    "login",
    "add-fund",
    "fund-detail",
    "tzzjj-detail",
    "frontend-url-match",
    "pre-project",
    "project-manage",
    "proj-detail",
    "business-detail",
    "project-pages",
    "all",
)
DEFAULT_CONTROLLER_ROOTS = (
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\ei-parent\ei-service\src\main\java\com\purvar\petou\ei\controller"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\service\ei-parent\ei-service\src\main\java\com\purvar\petou\ei\controller"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\ezgo-uim\uim-service\src\main\java\com\purvar\uim\service\controller"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\service\ezgo-uim\uim-service\src\main\java\com\purvar\uim\service\controller"),
)
DEFAULT_JAVA_SOURCE_ROOTS = (
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\ei-parent\ei-service\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\ei-parent\ei-facade\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\service\ei-parent\ei-service\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\service\ei-parent\ei-facade\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\ezgo-uim\uim-service\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\ezgo-uim\uim-facade\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\service\ezgo-uim\uim-service\src\main\java"),
    Path(r"D:\Auto_Testing\Project_Purvar\HZZB\service\ezgo-uim\uim-facade\src\main\java"),
)
USELESS_API_PATH_SEGMENTS = {
    "actuator",
    "debug",
    "health",
    "internal",
    "mock",
    "ping",
    "test",
}
USELESS_BUSINESS_ENDPOINTS = {
    # 旧的基金信息删除接口容易和真正的“删除基金”混淆；基金删除保留 /fundInfo/deleteInfo/{fundId}。
    ("DELETE", "/fundinfo/delete"),
}
# 业务辅助接口不再做模块级过滤。
# 下拉、基础信息回显、初始化数据、会议选择等接口会影响新增/编辑/删除冒烟测试的数据准备，
# 因此只要前端源码真实调用并且后端能匹配到接口名，就保留在对应二级模块中。
# 纯技术噪音或已确认废弃接口仍由 USELESS_API_PATH_SEGMENTS / USELESS_BUSINESS_ENDPOINTS 统一过滤。
GENERIC_FRONTEND_MODULE_NAMES = {
    # 后端 tag/字段名中的泛称，不能作为最终 UI 二级模块。
    "备份",
    "接口",
    "企业",
    "会议",
    "议案",
}
FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES = {
    # 工商/企业基础信息接口是“基本信息”表单里的辅助查询，后端 tag 常回填为“企业”，不能新建 ### 企业。
    ("GET", "/entbaseinfo/entinfobyentid/{param}"): ("基本信息", "企业基本信息"),
    # 定期分析报告的详情接口在流程/审批子页面中调用；主详情页同一模块已调用 epValueRpt 列表/新增/删除。
    ("GET", "/epvaluerpt/detail/{param}"): ("定期报告",),
    # 基金详情“返投项目”有隐藏的返投认定列表/新增/编辑详情页，归入同一业务模块。
    ("POST", "/backfill/list"): ("返投项目",),
    ("POST", "/backfill/add"): ("返投项目",),
    ("DELETE", "/backfill/delete/{param}"): ("返投项目",),
    ("GET", "/backfill/detail/{param}"): ("返投项目",),
}
FRONTEND_URL_ENDPOINT_CONTEXT_TERMS = {
    ("GET", "/entbaseinfo/entinfobyentid/{param}"): ("企业", "enteid", "qccselect", "entbaseinfo"),
    ("GET", "/epvaluerpt/detail/{param}"): ("定期报告", "定期分析报告", "epvalurpt", "periodicrep"),
    ("POST", "/backfill/list"): ("返投项目", "返投认定", "reinvestproj", "lastsuccess"),
    ("POST", "/backfill/add"): ("返投项目", "返投认定", "reinvestproj", "lastsuccess"),
    ("DELETE", "/backfill/delete/{param}"): ("返投项目", "返投认定", "reinvestproj", "lastsuccess"),
    ("GET", "/backfill/detail/{param}"): ("返投项目", "返投认定", "reinvestproj", "lastsuccess"),
}
FORCED_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE = {
    # 关键人士锁定的前端入口在子基金详情链路中，但基金详情也需要把这些接口展示到
    # “关键人士锁定”二级模块，避免只在 tzzjjDetail / frontend-url-match 汇总里出现。
    "关键人士锁定": (
        {
            "scenario": "fund-detail",
            "module_name": "关键人士锁定",
            "insert_after": "基本信息",
        },
    ),
}
BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE = {
    # 右侧详情菜单有些来自 /menuPermissions/menuPermissionsDetailList 的动态权限数据，
    # 前端源码里没有静态 Title 或 src/api 调用；但后端 controller 已存在时，按确认的
    # UI 二级模块补回页面清单。已有前端 src/api 定义的接口仍优先走前端链路。
    "基金社会公示": (
        {
            "scenario": "fund-detail",
            "module_name": "社会公示",
            "insert_after": "专家评审",
        },
    ),
    "基金专家评审": (
        {
            "scenario": "fund-detail",
            "module_name": "专家评审",
            "insert_after": "所属企业预审会",
        },
    ),
    "基金附件备案": (
        {
            "scenario": "fund-detail",
            "module_name": "申请材料",
            "insert_after": "关键人士锁定",
        },
    ),
    "基金管理人信息表": (
        {
            "scenario": "fund-detail",
            "module_name": "管理人信息",
            "insert_after": "账户信息",
        },
    ),
    "基金退出记录": (
        {
            "scenario": "fund-detail",
            "module_name": "退出决策",
            "insert_after": "基金分配",
        },
    ),
}
BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_NAME = {
    # 投前详情的“估值备案”来自动态菜单/新后端控制器，前端当前没有稳定的静态 src/api 入口。
    # 控制器没有类级 @Api(tags)，所以按 Controller 类名做直补，避免该二级模块漏出。
    "TzTProjValuationFilingController": (
        {
            "scenario": "proj-detail",
            "module_name": "估值备案",
            "insert_after": "资本战略委员",
        },
    ),
}
MODULE_MATCH_STOP_TERMS = {
    "基本信息",
    "不能为空",
    "请选择",
    "请输入",
    "关键字",
    "关键词",
    "新增",
    "编辑",
    "修改",
    "更新",
    "删除",
    "保存",
    "详情",
    "列表",
    "查询",
    "获取",
    "接口",
    "信息",
    "数据",
    "状态",
    "名称",
    "编号",
    "时间",
    "日期",
    "金额",
    "类型",
    "备注",
}
BASE_SCENARIO_KEYS = (
    "login",
    "add-fund",
    "fund-detail",
    "pre-project",
    "project-manage",
    "proj-detail",
    "business-detail",
)
PRIMARY_MODULE_BY_SCENARIO = {
    "login": "登录",
    "add-fund": "基金管理",
    "fund-detail": "基金管理",
    "tzzjj-detail": "基金管理",
    "pre-project": "项目管理",
    "project-manage": "项目管理",
    "proj-detail": "投前管理",
    "business-detail": "投后管理",
    "frontend-url-match": "前端URL后端匹配",
}
LOGIN_ENDPOINT_SPECS = (
    ("@/api/user", "getRsa", ("src/api/user.js",)),
    ("@/api/user", "login", ("src/store/modules/user.js",)),
    ("@/api/user", "checkLoginOa", ("src/permission.js",)),
    ("@/api/user", "getLinkById", ("src/permission.js",)),
    ("@/api/user", "getPassport", ("src/store/modules/user.js",)),
    ("@/api/user", "getFileUrlById", ("src/store/modules/user.js",)),
    ("@/api/user", "getAction", ("src/store/modules/user.js",)),
    ("@/api/ei-web/common", "getUserButtonPermissions", ("src/store/modules/user.js",)),
    ("@/api/ei-web/common", "getBtns", ("src/store/modules/user.js",)),
    ("@/api/user", "logout", ("src/store/modules/user.js",)),
)
LOGIN_DYNAMIC_ENDPOINT_OVERRIDES = {
    ("@/api/user", "getAction"): (
        "GET",
        "/service/getUserFuncPerm?serviceId=${funcPermId}&appId=${appId}",
        "获取用户功能权限",
    ),
}
LOGIN_INTERFACE_NAME_OVERRIDES = {
    ("POST", "/rsa"): "获取公钥",
    ("POST", "/user/login"): "用户登录",
    ("POST", "/dologinoa"): "OA单点登录",
    ("GET", "/oapush/getlinkbyid"): "获取OA推送链接",
    ("GET", "/getlastuserinfo"): "获取当前登录用户信息",
    ("GET", "/attach/getfileurlbyid"): "获取头像文件地址",
    ("GET", "/service/getuserfuncperm"): "获取用户功能权限",
    ("GET", "/proj/getuserbuttonpermissions"): "获取用户按钮权限",
    ("POST", "/process/configuration"): "流程开启配置",
    ("POST", "/user/logout"): "用户退出登录",
}
COMMON_DETAIL_MODULE_NAME_ALIASES = {
    # 这些名称在页面标题、moduleList key、弹窗标题中会混用。
    # 生成文档时统一成用户确认的二级模块名，避免同一业务被拆成多个标题。
    "合伙人信息": "投资人信息",
    "基金投委会": "基金投决会",
    "投委会": "基金投决会",
    "已投子基金": "已投基金",
    "已投子基金清单": "已投基金",
    "股权项目": "已投项目",
    "已投项目清单": "已投项目",
    "人员委派": "委派人员管理",
    "投资协议执行情况": "协议执行情况",
    "投后表决事项": "投后事项",
    "基金管理人": "管理人信息",
    "基金管理人信息": "管理人信息",
    "基金管理人信息表": "管理人信息",
    "管理人团队": "管理人信息",
    "基金附件备案表": "申请材料",
    "基金专家评审信息": "专家评审",
    "基金社会公示信息": "社会公示",
    "基金社会公示": "社会公示",
    "基金退出记录": "退出决策",
    "基金附件备案": "申请材料",
    "基金专家评审": "专家评审",
}
FUND_DETAIL_MODULE_NAME_ALIASES = {
    **COMMON_DETAIL_MODULE_NAME_ALIASES,
    # 基金详情右侧菜单部分来自动态权限数据；源码里的短标题要统一成业务菜单名。
    "预审会": "所属企业预审会",
    "支委会": "专家评审",
    "投审会": "所属企业投决会",
    "党组织": "所属企业党组织会",
    "市政府决策研究": "决策备案",
    "市国资委备案": "决策备案",
    "基金投决机构": "基金投决会",
}
PROJECT_DETAIL_MODULE_NAME_ALIASES = {
    **COMMON_DETAIL_MODULE_NAME_ALIASES,
    # 投前详情也使用同一批真实菜单名，避免只在基金详情里标准化。
    "预审会": "所属企业预审会",
    "支委会": "专家评审",
    "投审会": "所属企业投决会",
    "党组织": "所属企业党组织会",
    "资本战略委员会": "资本战略委员",
    "市政府决策研究": "决策备案",
    "市国资委备案": "决策备案",
    "项目估值备案表": "估值备案",
    "项目估值备案": "估值备案",
}
PROJECT_MANAGE_MODULE_NAME_ALIASES = {
    # ProjectManage 的两个 tab 是项目管理列表入口；输出时使用用户确认的真实二级模块名。
    "项目投前管理": "投前项目列表",
    "项目投后管理": "投后项目列表",
}
BUSINESS_DETAIL_MODULE_NAME_ALIASES = {
    **COMMON_DETAIL_MODULE_NAME_ALIASES,
    # 投后详情以右侧真实菜单/Title 为准；这些是页面里混用的旧叫法或 controller tag。
    "基本信息": "企业基本信息",
    "企业信息": "企业基本信息",
    "财务情况": "财务信息",
    "里程碑事件": "项目进展",
    "后续融资情况": "后续融资管理",
    "投后事项": "投后表决事项",
    "投后表决事项": "投后表决事项",
}
MODULE_NAME_ALIASES_BY_SCENARIO = {
    # 基金详情、投前管理详情、投后管理详情都走同一套输出标准化；
    # 后续如果用户确认新的页面别名，只追加到对应场景，避免影响无关页面。
    "project-manage": PROJECT_MANAGE_MODULE_NAME_ALIASES,
    "fund-detail": FUND_DETAIL_MODULE_NAME_ALIASES,
    "proj-detail": PROJECT_DETAIL_MODULE_NAME_ALIASES,
    "business-detail": BUSINESS_DETAIL_MODULE_NAME_ALIASES,
    # tzzjjDetail 和 frontend-url-match 也会把同一批接口补到总表；
    # 这里同步标准化，避免 all_api_map.md 中残留旧别名标题。
    "tzzjj-detail": COMMON_DETAIL_MODULE_NAME_ALIASES,
    "frontend-url-match": COMMON_DETAIL_MODULE_NAME_ALIASES,
}
MODULE_NAME_EXPANSIONS_BY_SCENARIO = {
    # 源码里把董事会和总经办会写成同一个 Title，但右侧真实菜单是两个二级模块；
    # 文档按菜单模块展开，接口在两个模块中各自保留，不做跨模块去重。
    "fund-detail": {
        "董事会/总经办会": ("所属企业总经办会", "所属企业董事会"),
    },
    "proj-detail": {
        "董事会/总经办会": ("所属企业总经办会", "所属企业董事会"),
    },
}
MODULE_ORDER_BY_SCENARIO = {
    "project-manage": (
        "投前项目列表",
        "投后项目列表",
    ),
    "fund-detail": (
        "基本信息",
        "关键人士锁定",
        "申请材料",
        "账户信息",
        "管理人信息",
        "投资人信息",
        "基金走访",
        "基金立项",
        "基金尽调",
        "所属企业预审会",
        "专家评审",
        "社会公示",
        "所属企业投决会",
        "所属企业党组织会",
        "所属企业总经办会",
        "所属企业董事会",
        "资本投审会",
        "资本党委会",
        "资本总经办会",
        "资本董事会",
        "决策备案",
        "基金投决会",
        "协议签订",
        "基金出资",
        "基金业绩",
        "已投基金",
        "已投项目",
        "招商引资",
        "返投项目",
        "我方定期估值",
        "委派人员管理",
        "协议执行情况",
        "投后事项",
        "定期报告",
        "投后管理报告",
        "基金分配",
        "退出决策",
        "文件库",
    ),
    "proj-detail": (
        "基本信息",
        "项目立项",
        "项目尽调",
        "所属企业预审会",
        "专家评审",
        "所属企业投决会",
        "所属企业党组织会",
        "所属企业总经办会",
        "所属企业董事会",
        "资本投审会",
        "资本党委会",
        "资本总经办会",
        "资本战略委员",
        "资本董事会",
        "估值备案",
        "决策备案",
        "基金投决会",
        "协议签订",
        "项目出资",
        "文件库",
    ),
    "business-detail": (
        "企业基本信息",
        "财务信息",
        "项目走访",
        "项目进展",
        "后续融资管理",
        "委派人员管理",
        "投后表决事项",
        "我方定期估值",
        "定期报告",
        "项目回收款",
        "人才引进情况",
        "盈利预测",
        "投后管理报告",
        "协议执行情况",
        "文件库",
    ),
}
MODULE_CLONES_BY_SCENARIO = {
    "fund-detail": {
        # 这些基金详情真实菜单名来自动态权限/会议类型配置；前端详情页复用同一套会议组件，
        # 只通过 meetingType 区分业务，所以输出时按菜单拆成独立二级模块，接口不跨模块去重。
        "所属企业投决会": ("资本投审会",),
        "所属企业党组织会": ("资本党委会",),
        "所属企业总经办会": ("资本总经办会",),
        "所属企业董事会": ("资本董事会",),
    },
    "proj-detail": {
        # 项目详情右侧菜单同样来自动态权限数据；页面源码里仍复用所属企业会议组件和短标题。
        # 输出按真实项目菜单拆分资本会议模块，接口保留在各自二级模块内，不做跨模块去重。
        "所属企业投决会": ("资本投审会",),
        "所属企业党组织会": ("资本党委会",),
        "所属企业总经办会": ("资本总经办会",),
        "所属企业董事会": ("资本战略委员", "资本董事会"),
    },
}
MODULE_ALLOWLIST_BY_SCENARIO = {
    # ProjectManage 只保留两个项目列表入口 tab，名称按用户确认的列表模块输出。
    "project-manage": MODULE_ORDER_BY_SCENARIO["project-manage"],
    # 基金详情以用户确认的右侧真实菜单为准，过滤掉前端补充匹配中可能出现的旧短名/泛名。
    "fund-detail": MODULE_ORDER_BY_SCENARIO["fund-detail"],
    # 投前项目详情也以右侧真实菜单为准，过滤内审会、决策等已废弃/短标题模块。
    "proj-detail": MODULE_ORDER_BY_SCENARIO["proj-detail"],
    # 投后项目详情同样只保留页面真实 Title/右侧菜单模块，防止后端 tag 被追加成二级模块。
    "business-detail": MODULE_ORDER_BY_SCENARIO["business-detail"],
}
MAPPING_METHODS = {
    "GetMapping": "GET",
    "PostMapping": "POST",
    "PutMapping": "PUT",
    "PatchMapping": "PATCH",
    "DeleteMapping": "DELETE",
}
_GLOBAL_PATH_CONSTANTS: dict[str, str] | None = None
_CONTROLLER_API_NAME_LOOKUP: dict[tuple[str, str], str] | None = None
_CONTROLLER_API_NAME_BY_PATH: dict[str, str] | None = None
_CONTROLLER_MODULE_NAME_LOOKUP: dict[tuple[str, str], str] | None = None
_CONTROLLER_MODULE_NAME_BY_PATH: dict[str, str] | None = None
_CONTROLLER_ENDPOINTS_CACHE: list["ControllerEndpointRecord"] | None = None
_PROJECT_API_ENDPOINTS_CACHE: dict[str, list["EndpointRecord"]] = {}


@dataclass
class ImportItem:
    local_name: str
    imported_name: str
    source: str
    statement: str


@dataclass
class EndpointRecord:
    function_name: str
    method: str
    url: str
    interface_name: str
    module_name: str
    api_file: str
    api_line: int
    comment_text: str = ""


@dataclass
class InterfaceRecord:
    function_name: str
    method: str
    url: str
    interface_name: str
    module_name: str
    api_file: str
    api_line: int
    component_files: list[str] = field(default_factory=list)
    modal_title: str = ""


@dataclass
class ComponentEndpointUsage:
    endpoint: EndpointRecord
    modal_title: str = ""


@dataclass
class MethodContext:
    name: str
    body: str
    modal_titles: list[str] = field(default_factory=list)
    state_refs: set[str] = field(default_factory=set)
    assignments: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class ModuleRecord:
    module_name: str
    component_files: list[str] = field(default_factory=list)
    interfaces: list[InterfaceRecord] = field(default_factory=list)


@dataclass
class ModuleAssignmentContext:
    module_name: str
    component_files: list[str]
    terms: list[str]
    raw_text: str = ""
    endpoint_keys: set[tuple[str, str]] = field(default_factory=set)
    result_index: int = -1
    module_index: int = -1


@dataclass
class ScenarioResult:
    scenario: str
    title: str
    notes: list[str]
    entry_files: list[str]
    modules: list[ModuleRecord]
    primary_module_name: str = ""


@dataclass
class ControllerEndpointRecord:
    method: str
    path: str
    interface_name: str
    module_name: str
    function_name: str = ""
    api_file: str = ""
    api_line: int = 0
    raw_path: str = ""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="按前端页面链路反查模块接口并输出文档。")
    parser.add_argument("--project-root", required=True, help="前端项目根目录，例如 D:\\Auto_Testing\\Project_Purvar\\HZZB\\ei-view")
    parser.add_argument(
        "--scenario",
        required=True,
        choices=SCENARIO_CHOICES,
        help="分析场景：登录 / 新增基金 / 基金详情 / 子基金详情 / 前端URL后端匹配 / PreProject / ProjectManage / projDetail / businessDetail / 新增四页集合 / 全部",
    )
    parser.add_argument("--output-dir", required=True, help="输出目录。")
    parser.add_argument(
        "--append-combined",
        action="store_true",
        help="把本次结果追加或更新到 all_api_map.md 和 all_api_doc_tool_input.txt；已存在的场景标题会自动替换为最新内容。",
    )
    return parser.parse_args()


def read_text(path: Path) -> str:
    for encoding in TEXT_ENCODINGS:
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="latin-1")


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def project_src(project_root: Path) -> Path:
    return project_root / "src"


def normalize_rel(path: Path, base: Path) -> str:
    return path.resolve().relative_to(base.resolve()).as_posix()


def display_source_path(path: Path | str, project_root: Path) -> str:
    source_path = Path(path)
    try:
        return normalize_rel(source_path, project_root)
    except ValueError:
        return source_path.as_posix()


def normalize_backend_path(raw_path: str) -> str:
    value = str(raw_path or "").strip()
    if not value:
        return "/"
    value = re.sub(r"^https?://[^/]+", "", value, flags=re.I)
    value = value.replace("\\", "/")
    value = value.split("?", 1)[0].strip()
    # Frontend API files often build paths with `${api.urlApi}foo/bar`.
    # That template value is only a service base URL, not part of the backend route.
    value = re.sub(r"^\$\{\s*api\.[^}]+\}\s*/?", "/", value)
    value = re.sub(r"\$\{[^}]+\}", "{param}", value)
    value = re.sub(r"\{[^}/]+\}", "{param}", value)
    if not value.startswith("/"):
        value = "/" + value
    value = re.sub(r"/{2,}", "/", value)
    value = value.rstrip("/") or "/"
    return value.lower()


def display_api_url(raw_url: str) -> str:
    """Return a clean path for Markdown/doc-tool output.

    Frontend API files often contain long template literals such as
    `${api.urlApi}foo?pageSize=${params.pageSize}`. Matching already uses the
    normalized backend path; output should show the readable route, not the JS
    string assembly.
    """
    value = str(raw_url or "").strip()
    if not value:
        return "/"
    value = re.sub(r"^https?://[^/]+", "", value, flags=re.I)
    value = value.replace("\\", "/")
    value = value.split("?", 1)[0].strip()
    value = re.sub(r"^\$\{\s*api\.[^}]+\}\s*/?", "/", value)
    value = re.sub(r"\$\{[^}]+\}", "{param}", value)
    value = re.sub(r"\s+", "", value)
    if not value.startswith("/"):
        value = "/" + value
    value = re.sub(r"/{2,}", "/", value)
    return value.rstrip("/") or "/"


def join_backend_paths(base_path: str, method_path: str) -> str:
    base = str(base_path or "").strip()
    sub = str(method_path or "").strip()
    if not base:
        return sub or "/"
    if not sub:
        return base or "/"
    return f"{base.rstrip('/')}/{sub.lstrip('/')}"


def strip_block_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def strip_html_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def strip_full_line_comments(text: str) -> str:
    return re.sub(r"(?m)^\s*//.*$", "", text)


def strip_js_comments(text: str) -> str:
    return strip_full_line_comments(strip_block_comments(text))


def normalize_module_match_text(value: str) -> str:
    return re.sub(r"\s+", "", str(value or "")).replace("关键人事", "关键人士")


def normalize_controller_module_name(value: str) -> str:
    return normalize_module_match_text(value).strip()


def is_generic_controller_module_name(value: str) -> bool:
    normalized = normalize_controller_module_name(value)
    return normalized in {"接口", "相关接口", "接口管理", "接口列表"}


def is_generic_frontend_module_name(value: str) -> bool:
    normalized = strip_controller_module_suffix(value)
    return not normalized or normalized in GENERIC_FRONTEND_MODULE_NAMES


def is_weak_module_match_term(term: str) -> bool:
    value = normalize_module_match_text(term)
    if len(value) < 3:
        return True
    if value in MODULE_MATCH_STOP_TERMS:
        return True
    if value.startswith(("请输入", "请选择")) and len(value) <= 6:
        return True
    if value.endswith(("不能为空", "请选择", "请输入")) and len(value) <= 8:
        return True
    return False


def extract_module_match_terms(text: str) -> list[str]:
    clean_text = re.sub(r"<style\b[\s\S]*?</style>", " ", str(text or ""), flags=re.I)
    terms: list[str] = []
    for match in re.finditer(r"[\u4e00-\u9fff]{2,}", clean_text):
        term = normalize_module_match_text(match.group(0))
        if not is_weak_module_match_term(term):
            terms.append(term)
    return unique_texts(terms)


def find_module_match_term(module_terms: Iterable[str], endpoint_terms: Iterable[str]) -> str:
    module_blob = normalize_module_match_text(" ".join(module_terms))
    if not module_blob:
        return ""

    candidates: set[str] = set()
    for raw_term in endpoint_terms:
        term = normalize_module_match_text(raw_term)
        if is_weak_module_match_term(term):
            continue
        for length in range(min(len(term), 12), 3, -1):
            for start in range(0, len(term) - length + 1):
                candidate = term[start : start + length]
                if not is_weak_module_match_term(candidate):
                    candidates.add(candidate)

    for candidate in sorted(candidates, key=lambda item: (-len(item), item)):
        if candidate in module_blob:
            return candidate
    return ""


def clean_js_comment_text(text: str) -> str:
    lines: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        line = re.sub(r"^/\*+", "", line)
        line = re.sub(r"\*/$", "", line)
        line = re.sub(r"^//", "", line)
        line = re.sub(r"^\*", "", line)
        line = line.strip()
        if line:
            lines.append(line)
    return " ".join(lines).strip()


def extract_preceding_comment(text: str, start_index: int) -> str:
    """Return the contiguous JS comment block immediately above a function."""
    lines = text[:start_index].splitlines()
    index = len(lines) - 1
    while index >= 0 and not lines[index].strip():
        index -= 1

    comments: list[str] = []
    while index >= 0:
        stripped = lines[index].strip()
        if stripped.startswith("//"):
            comments.append(stripped)
            index -= 1
            continue
        if "*/" in stripped:
            block_lines: list[str] = []
            while index >= 0:
                block_lines.append(lines[index].strip())
                if "/*" in lines[index]:
                    break
                index -= 1
            comments.append("\n".join(reversed(block_lines)))
            break
        break

    return clean_js_comment_text("\n".join(reversed(comments)))


def split_top_level_items(text: str) -> list[str]:
    items: list[str] = []
    current: list[str] = []
    paren_depth = 0
    brace_depth = 0
    bracket_depth = 0
    quote_char = ""
    escape = False

    for char in text:
        if quote_char:
            current.append(char)
            if escape:
                escape = False
            elif char == "\\":
                escape = True
            elif char == quote_char:
                quote_char = ""
            continue

        if char in {'"', "'"}:
            quote_char = char
            current.append(char)
            continue

        if char == "(":
            paren_depth += 1
        elif char == ")":
            paren_depth = max(paren_depth - 1, 0)
        elif char == "{":
            brace_depth += 1
        elif char == "}":
            brace_depth = max(brace_depth - 1, 0)
        elif char == "[":
            bracket_depth += 1
        elif char == "]":
            bracket_depth = max(bracket_depth - 1, 0)
        elif char == "," and paren_depth == 0 and brace_depth == 0 and bracket_depth == 0:
            item = "".join(current).strip()
            if item:
                items.append(item)
            current = []
            continue

        current.append(char)

    tail = "".join(current).strip()
    if tail:
        items.append(tail)
    return items


def read_annotation_expression(params: str, start_index: int) -> str:
    current: list[str] = []
    paren_depth = 0
    brace_depth = 0
    bracket_depth = 0
    quote_char = ""
    escape = False

    for char in params[start_index:]:
        if quote_char:
            current.append(char)
            if escape:
                escape = False
            elif char == "\\":
                escape = True
            elif char == quote_char:
                quote_char = ""
            continue

        if char in {'"', "'"}:
            quote_char = char
            current.append(char)
            continue

        if char == "(":
            paren_depth += 1
        elif char == ")":
            if paren_depth == 0 and brace_depth == 0 and bracket_depth == 0:
                break
            paren_depth = max(paren_depth - 1, 0)
        elif char == "{":
            brace_depth += 1
        elif char == "}":
            brace_depth = max(brace_depth - 1, 0)
        elif char == "[":
            bracket_depth += 1
        elif char == "]":
            bracket_depth = max(bracket_depth - 1, 0)
        elif char == "," and paren_depth == 0 and brace_depth == 0 and bracket_depth == 0:
            break

        current.append(char)

    return "".join(current).strip()


def extract_annotation_assignment(params: str, field_names: Iterable[str]) -> str:
    for field_name in field_names:
        match = re.search(rf"\b{re.escape(field_name)}\s*=\s*", params)
        if match:
            return read_annotation_expression(params, match.end())

    stripped = params.strip()
    if stripped and "=" not in stripped:
        return stripped
    return ""


def extract_java_string_constants(text: str) -> dict[str, str]:
    constants: dict[str, str] = {}
    for match in re.finditer(
        r"\b(?:public|protected|private)?\s*(?:static\s+final\s+)?String\s+([A-Z][A-Z0-9_]*)\s*=\s*\"([^\"]+)\"",
        text,
    ):
        value = match.group(2).strip()
        if value:
            constants[match.group(1)] = value
    return constants


def build_global_path_constants() -> dict[str, str]:
    constants: dict[str, str] = {}
    conflicts: set[str] = set()

    # 允许从 service java 源码里补到控制器引用的路径常量，但只接受“唯一且看起来像 URL 路径”的常量值。
    for source_root in DEFAULT_JAVA_SOURCE_ROOTS:
        if not source_root.is_dir():
            continue
        for file_path in source_root.rglob("*.java"):
            text = read_text(file_path)
            for name, value in extract_java_string_constants(text).items():
                if "/" not in value:
                    continue
                if name in conflicts:
                    continue
                if name in constants and constants[name] != value:
                    constants.pop(name, None)
                    conflicts.add(name)
                    continue
                constants[name] = value
    return constants


def get_global_path_constants() -> dict[str, str]:
    global _GLOBAL_PATH_CONSTANTS
    if _GLOBAL_PATH_CONSTANTS is None:
        _GLOBAL_PATH_CONSTANTS = build_global_path_constants()
    return _GLOBAL_PATH_CONSTANTS


def resolve_mapping_values(expr: str, constants: dict[str, str]) -> list[str]:
    value = str(expr or "").strip()
    if not value:
        return []

    if value.startswith("{") and value.endswith("}"):
        nested_values: list[str] = []
        for item in split_top_level_items(value[1:-1]):
            nested_values.extend(resolve_mapping_values(item, constants))
        return unique_texts(nested_values)

    literal_match = re.fullmatch(r"['\"]([^'\"]+)['\"]", value)
    if literal_match:
        return [literal_match.group(1).strip()]

    identifier_match = re.fullmatch(r"(?:[A-Za-z_]\w*\.)?([A-Z][A-Z0-9_]*)", value)
    if identifier_match:
        constant_value = constants.get(identifier_match.group(1))
        return [constant_value] if constant_value else []

    if "/" in value and '"' not in value and "'" not in value:
        return [value]

    return []


def extract_request_methods(params: str, default_method: str = "GET") -> list[str]:
    methods = [match.group(1).upper() for match in re.finditer(r"RequestMethod\.([A-Z]+)", params)]
    return unique_texts(methods) or [default_method]


def extract_annotation_name(annotation: str) -> str:
    match = re.match(r"@([A-Za-z_]\w*)", annotation.strip())
    return match.group(1) if match else ""


def extract_annotation_params(annotation: str) -> str:
    start = annotation.find("(")
    end = annotation.rfind(")")
    if start == -1 or end == -1 or end <= start:
        return ""
    return annotation[start + 1 : end].strip()


def extract_java_annotation_groups(text: str) -> list[tuple[list[str], int]]:
    groups: list[tuple[list[str], int]] = []
    pending_annotations: list[str] = []
    current_annotation: list[str] = []
    paren_balance = 0

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()

        if current_annotation:
            current_annotation.append(stripped)
            paren_balance += stripped.count("(") - stripped.count(")")
            if paren_balance <= 0:
                pending_annotations.append(" ".join(part for part in current_annotation if part))
                current_annotation = []
            continue

        if stripped.startswith("@"):
            current_annotation = [stripped]
            paren_balance = stripped.count("(") - stripped.count(")")
            if paren_balance <= 0:
                pending_annotations.append(stripped)
                current_annotation = []
            continue

        if re.search(r"\b(?:public|protected|private)\b[^{;=]*\(", stripped):
            if pending_annotations:
                groups.append((pending_annotations.copy(), line_number))
                pending_annotations.clear()
            continue

        if not stripped or stripped.startswith(("//", "/*", "*", "*/")) or stripped in {"{", "}"}:
            continue

        pending_annotations.clear()

    return groups


def extract_class_request_paths(text: str, constants: dict[str, str]) -> list[str]:
    class_match = re.search(r"\bclass\b\s+[A-Za-z_]\w*", text)
    prelude = text[: class_match.start()] if class_match else text
    request_mappings = list(re.finditer(r"@RequestMapping\s*\(([\s\S]*?)\)", prelude))
    if not request_mappings:
        return [""]

    params = request_mappings[-1].group(1)
    paths = resolve_mapping_values(extract_annotation_assignment(params, ("value", "path")), constants)
    return paths or [""]


def extract_mapping_annotations(annotations: list[str], constants: dict[str, str]) -> list[tuple[str, str]]:
    mappings: list[tuple[str, str]] = []
    api_operation_method = extract_api_operation_http_method(annotations) or "GET"

    for annotation in annotations:
        annotation_name = extract_annotation_name(annotation)
        params = extract_annotation_params(annotation)
        if annotation_name in MAPPING_METHODS:
            method = MAPPING_METHODS[annotation_name]
            paths = resolve_mapping_values(extract_annotation_assignment(params, ("value", "path")), constants) or [""]
            mappings.extend((method, path) for path in paths)
        elif annotation_name == "RequestMapping":
            methods = extract_request_methods(params, default_method=api_operation_method)
            paths = resolve_mapping_values(extract_annotation_assignment(params, ("value", "path")), constants) or [""]
            for method in methods:
                mappings.extend((method, path) for path in paths)

    return mappings


def extract_api_operation_http_method(annotations: list[str]) -> str:
    for annotation in annotations:
        if extract_annotation_name(annotation) != "ApiOperation":
            continue
        params = extract_annotation_params(annotation)
        value_expr = extract_annotation_assignment(params, ("httpMethod",))
        values = resolve_mapping_values(value_expr, {})
        if values:
            return values[0].strip().upper()
        match = re.search(r'httpMethod\s*=\s*"([^"]+)"', params)
        if match:
            return match.group(1).strip().upper()
    return ""


def extract_api_operation_value(annotations: list[str]) -> str:
    for annotation in annotations:
        if extract_annotation_name(annotation) != "ApiOperation":
            continue
        params = extract_annotation_params(annotation)
        value_expr = extract_annotation_assignment(params, ("value",))
        values = resolve_mapping_values(value_expr, {})
        if values:
            return values[0]
        match = re.search(r'value\s*=\s*"([^"]+)"', params)
        if match:
            return match.group(1).strip()
    return ""


def extract_controller_api_tag(text: str) -> str:
    class_match = re.search(r"\bclass\b\s+[A-Za-z_]\w*", text)
    prelude = text[: class_match.start()] if class_match else text
    api_annotations = list(re.finditer(r"@Api\s*\(([\s\S]*?)\)", prelude))
    if not api_annotations:
        return ""

    params = api_annotations[-1].group(1)
    tags_expr = extract_annotation_assignment(params, ("tags", "value"))
    values = resolve_mapping_values(tags_expr, {})
    if not values:
        match = re.search(r'tags\s*=\s*"([^"]+)"', params)
        if match:
            values = [match.group(1).strip()]

    for value in values:
        module_name = normalize_controller_module_name(value)
        if module_name:
            return module_name
    return ""


def extract_java_method_name_at_line(text: str, line_number: int) -> str:
    # extract_java_annotation_groups() 记录的是方法声明行；这里保留 Java 方法名，
    # 便于后端直补接口也能生成稳定的函数字段。
    lines = text.splitlines()
    start = max(line_number - 1, 0)
    for line in lines[start : min(start + 6, len(lines))]:
        match = re.search(r"\b(?:public|protected|private)\b[^{;=]*\s+([A-Za-z_]\w*)\s*\(", line)
        if match:
            return match.group(1)
    return ""


def build_controller_api_routes(controller_path: Path) -> list[ControllerEndpointRecord]:
    text = read_text(controller_path)
    constants = {**get_global_path_constants(), **extract_java_string_constants(text)}
    class_paths = extract_class_request_paths(text, constants)
    module_name = extract_controller_api_tag(text)
    routes: list[ControllerEndpointRecord] = []

    # 只接受控制器里显式标注的 ApiOperation，并用 method + 归一化 path 做匹配，不做语义猜测。
    # 前端 URL 补充接口的模块名优先取类级 @Api(tags)，避免把独立业务模块误塞到页面默认模块。
    for annotations, line_number in extract_java_annotation_groups(text):
        interface_name = extract_api_operation_value(annotations)
        if not interface_name:
            continue
        function_name = extract_java_method_name_at_line(text, line_number)
        for method, method_path in extract_mapping_annotations(annotations, constants):
            for class_path in class_paths:
                raw_path = join_backend_paths(class_path, method_path)
                full_path = normalize_backend_path(raw_path)
                routes.append(
                    ControllerEndpointRecord(
                        method=method.upper(),
                        path=full_path,
                        interface_name=interface_name,
                        module_name=module_name,
                        function_name=function_name,
                        api_file=controller_path.as_posix(),
                        api_line=line_number,
                        raw_path=raw_path,
                    )
                )
    return routes


def collect_controller_api_routes() -> list[ControllerEndpointRecord]:
    global _CONTROLLER_ENDPOINTS_CACHE
    if _CONTROLLER_ENDPOINTS_CACHE is not None:
        return _CONTROLLER_ENDPOINTS_CACHE

    routes: list[ControllerEndpointRecord] = []
    seen: set[tuple[str, str, str, str, str]] = set()
    for controller_root in DEFAULT_CONTROLLER_ROOTS:
        if not controller_root.is_dir():
            continue
        for controller_path in controller_root.rglob("*.java"):
            for route in build_controller_api_routes(controller_path):
                key = (
                    route.method,
                    route.path,
                    route.interface_name,
                    route.module_name,
                    route.api_file,
                )
                if key in seen:
                    continue
                seen.add(key)
                routes.append(route)

    _CONTROLLER_ENDPOINTS_CACHE = routes
    return routes


def build_controller_api_lookups() -> tuple[
    dict[tuple[str, str], str],
    dict[str, str],
    dict[tuple[str, str], str],
    dict[str, str],
]:
    exact_lookup: dict[tuple[str, str], str] = {}
    path_name_candidates: dict[str, set[str]] = {}
    module_lookup: dict[tuple[str, str], str] = {}
    path_module_candidates: dict[str, set[str]] = {}

    for route in collect_controller_api_routes():
        exact_lookup.setdefault((route.method, route.path), route.interface_name)
        path_name_candidates.setdefault(route.path, set()).add(route.interface_name)
        if route.module_name:
            module_lookup.setdefault((route.method, route.path), route.module_name)
            path_module_candidates.setdefault(route.path, set()).add(route.module_name)

    path_lookup = {
        path: next(iter(interface_names))
        for path, interface_names in path_name_candidates.items()
        if len(interface_names) == 1
    }
    path_module_lookup = {
        path: next(iter(module_names))
        for path, module_names in path_module_candidates.items()
        if len(module_names) == 1
    }
    return exact_lookup, path_lookup, module_lookup, path_module_lookup


def build_controller_api_name_lookup() -> tuple[dict[tuple[str, str], str], dict[str, str]]:
    exact_lookup, path_lookup, _module_lookup, _path_module_lookup = build_controller_api_lookups()
    return exact_lookup, path_lookup


def get_controller_api_lookups() -> tuple[
    dict[tuple[str, str], str],
    dict[str, str],
    dict[tuple[str, str], str],
    dict[str, str],
]:
    global _CONTROLLER_API_NAME_LOOKUP, _CONTROLLER_API_NAME_BY_PATH
    global _CONTROLLER_MODULE_NAME_LOOKUP, _CONTROLLER_MODULE_NAME_BY_PATH
    if (
        _CONTROLLER_API_NAME_LOOKUP is None
        or _CONTROLLER_API_NAME_BY_PATH is None
        or _CONTROLLER_MODULE_NAME_LOOKUP is None
        or _CONTROLLER_MODULE_NAME_BY_PATH is None
    ):
        (
            _CONTROLLER_API_NAME_LOOKUP,
            _CONTROLLER_API_NAME_BY_PATH,
            _CONTROLLER_MODULE_NAME_LOOKUP,
            _CONTROLLER_MODULE_NAME_BY_PATH,
        ) = build_controller_api_lookups()
    return (
        _CONTROLLER_API_NAME_LOOKUP,
        _CONTROLLER_API_NAME_BY_PATH,
        _CONTROLLER_MODULE_NAME_LOOKUP,
        _CONTROLLER_MODULE_NAME_BY_PATH,
    )


def get_controller_api_name_lookup() -> tuple[dict[tuple[str, str], str], dict[str, str]]:
    exact_lookup, path_lookup, _module_lookup, _path_module_lookup = get_controller_api_lookups()
    return exact_lookup, path_lookup


def get_controller_module_name_lookup() -> tuple[dict[tuple[str, str], str], dict[str, str]]:
    _exact_lookup, _path_lookup, module_lookup, path_module_lookup = get_controller_api_lookups()
    return module_lookup, path_module_lookup


def resolve_interface_name(method: str, url: str) -> str:
    exact_lookup, path_lookup = get_controller_api_name_lookup()
    normalized_path = normalize_backend_path(url)
    normalized_method = str(method or "").strip().upper() or "UNKNOWN"
    return exact_lookup.get((normalized_method, normalized_path), path_lookup.get(normalized_path, ""))


def resolve_module_name(method: str, url: str) -> str:
    module_lookup, path_module_lookup = get_controller_module_name_lookup()
    normalized_path = normalize_backend_path(url)
    normalized_method = str(method or "").strip().upper() or "UNKNOWN"
    return module_lookup.get((normalized_method, normalized_path), path_module_lookup.get(normalized_path, ""))


def iter_import_statements(text: str) -> Iterable[str]:
    clean_text = strip_block_comments(text)
    buffer: list[str] = []
    collecting = False

    for raw_line in clean_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if not collecting:
            if not line.startswith("import "):
                continue
            buffer = [line]
            collecting = True
        else:
            buffer.append(line)

        merged = " ".join(buffer)
        if re.search(r"\bfrom\s+['\"][^'\"]+['\"]\s*;?$", merged) or re.search(r"^import\s+['\"][^'\"]+['\"]\s*;?$", merged):
            collecting = False
            yield merged
            buffer = []


def strip_import_statements(text: str) -> str:
    clean_text = strip_block_comments(text)
    output_lines: list[str] = []
    buffer: list[str] = []
    collecting = False

    for raw_line in clean_text.splitlines():
        line = raw_line.strip()
        if not collecting:
            if not line.startswith("import "):
                output_lines.append(raw_line)
                continue
            buffer = [line]
            collecting = True
        else:
            buffer.append(line)

        merged = " ".join(buffer)
        if re.search(r"\bfrom\s+['\"][^'\"]+['\"]\s*;?$", merged) or re.search(r"^import\s+['\"][^'\"]+['\"]\s*;?$", merged):
            collecting = False
            buffer = []

    return "\n".join(output_lines)


def parse_import_statement(statement: str) -> list[ImportItem]:
    if re.match(r"^import\s+['\"][^'\"]+['\"]\s*;?$", statement):
        return []

    match = re.match(r"^import\s+(.+?)\s+from\s+['\"]([^'\"]+)['\"]\s*;?$", statement)
    if not match:
        return []

    spec = match.group(1).strip()
    source = match.group(2).strip()
    items: list[ImportItem] = []

    named_part = ""
    default_part = spec

    if "{" in spec and "}" in spec:
        default_part = spec[: spec.index("{")].rstrip(", ").strip()
        named_part = spec[spec.index("{") + 1 : spec.rindex("}")]

    if default_part and not default_part.startswith("*"):
        items.append(
            ImportItem(
                local_name=default_part,
                imported_name="default",
                source=source,
                statement=statement,
            )
        )

    if named_part:
        for part in named_part.split(","):
            token = part.strip()
            if not token:
                continue
            if " as " in token:
                imported_name, local_name = [item.strip() for item in token.split(" as ", 1)]
            else:
                imported_name = token
                local_name = token
            items.append(
                ImportItem(
                    local_name=local_name,
                    imported_name=imported_name,
                    source=source,
                    statement=statement,
                )
            )

    return items


def extract_imports(path: Path) -> list[ImportItem]:
    text = read_text(path)
    imports: list[ImportItem] = []
    for statement in iter_import_statements(text):
        imports.extend(parse_import_statement(statement))
    return imports


def resolve_module_path(path_without_ext: Path, extensions: Iterable[str]) -> Path | None:
    if path_without_ext.is_file():
        return path_without_ext

    if path_without_ext.suffix:
        if path_without_ext.is_file():
            return path_without_ext
        return None

    for ext in extensions:
        candidate = path_without_ext.with_suffix(ext)
        if candidate.is_file():
            return candidate

    if path_without_ext.is_dir():
        for ext in extensions:
            candidate = path_without_ext / f"index{ext}"
            if candidate.is_file():
                return candidate

    for ext in extensions:
        candidate = path_without_ext / f"index{ext}"
        if candidate.is_file():
            return candidate

    return None


def resolve_import_path(project_root: Path, current_file: Path, source: str) -> Path | None:
    if source.startswith("@/"):
        base = project_src(project_root) / source[2:]
    elif source.startswith("."):
        base = (current_file.parent / source).resolve()
    else:
        return None
    return resolve_module_path(base, SOURCE_EXTENSIONS)


def resolve_api_path(project_root: Path, source: str, current_file: Path | None = None) -> Path | None:
    if source.startswith("@/api/"):
        base = project_src(project_root) / source[2:]
    elif source.startswith(".") and current_file is not None:
        base = (current_file.parent / source).resolve()
    else:
        return None

    resolved = resolve_module_path(base, API_EXTENSIONS)
    if resolved is None:
        return None

    try:
        resolved.relative_to(project_src(project_root) / "api")
    except ValueError:
        # 只把真正落到 src/api 下的相对导入当作接口文件；
        # 例如同目录的 serviceAPI.config.js 不能误当成 API 清单来源。
        return None
    return resolved


def resolve_router_view_path(project_root: Path, router_ref: str) -> Path | None:
    base = project_src(project_root) / "views" / router_ref
    return resolve_module_path(base, SOURCE_EXTENSIONS)


def to_kebab_case(name: str) -> str:
    converted = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", name)
    converted = converted.replace("_", "-")
    return converted.lower()


def extract_template(text: str) -> str:
    start_match = re.search(r"<template\b[^>]*>", text, flags=re.S)
    if not start_match:
        return ""

    script_match = re.search(r"<script\b", text[start_match.end() :], flags=re.S)
    search_end = start_match.end() + script_match.start() if script_match else len(text)
    end_index = text.rfind("</template>", start_match.end(), search_end)
    if end_index == -1:
        return ""

    # Vue 模板里常有内层 <template slot-scope>；必须取到顶层 template 结束，
    # 否则新增/编辑弹窗等后半段组件会被截断，导致子组件接口漏抓。
    return text[start_match.end() : end_index]


def extract_script(text: str) -> str:
    match = re.search(r"<script[^>]*>(.*?)</script>", text, flags=re.S)
    return match.group(1) if match else text


def unique_texts(values: Iterable[str]) -> list[str]:
    unique: OrderedDict[str, None] = OrderedDict()
    for value in values:
        item = value.strip()
        if not item:
            continue
        unique[item] = None
    return list(unique.keys())


def extract_modal_titles(text: str) -> list[str]:
    return [item[2] for item in extract_modal_title_matches(text)]


def extract_modal_title_matches(text: str) -> list[tuple[int, int, str]]:
    # 只提取 this.modalTitle 的字面量赋值，避免把运行时拼接值误当成稳定标题。
    clean_text = strip_js_comments(text)
    patterns = (
        r"this\.modalTitle\s*=\s*'([^'\n]+)'",
        r'this\.modalTitle\s*=\s*"([^"\n]+)"',
        r"this\.modalTitle\s*=\s*`([^`\n]+)`",
    )
    values: list[tuple[int, int, str]] = []
    for pattern in patterns:
        values.extend((match.start(), match.end(), match.group(1).strip()) for match in re.finditer(pattern, clean_text))

    unique: OrderedDict[tuple[int, int, str], None] = OrderedDict()
    for item in values:
        unique[item] = None
    return list(unique.keys())


def collect_component_title_candidates(component_path: Path) -> list[str]:
    text = read_text(component_path)
    script_text = extract_script(text)
    return extract_modal_titles(script_text)


def is_modal_context_noise_ref(name: str) -> bool:
    lower_name = name.lower()
    if lower_name in {
        "modaltitle",
        "submitloading",
        "confirmloading",
        "confirmfeedloading",
        "btnloading",
        "loading",
        "isedit",
        "isview",
        "isshow",
        "issubmitting",
    }:
        return True
    return any(token in lower_name for token in ("dialog", "visible", "loading", "drawer", "modal", "popup", "show"))


def extract_method_state_refs(text: str) -> set[str]:
    clean_text = strip_js_comments(text)
    refs = {
        match.group(1)
        for match in re.finditer(r"\bthis\.([A-Za-z_]\w*)", clean_text)
        if not is_modal_context_noise_ref(match.group(1))
    }
    return refs


def extract_method_assignments(text: str) -> dict[str, list[str]]:
    clean_text = strip_js_comments(text)
    assignments: dict[str, list[str]] = {}
    pattern = re.compile(
        r"\bthis\.([A-Za-z_]\w*)\s*=\s*(true|false|[-]?\d+|\"[^\"]*\"|'[^']*'|`[^`]*`)"
    )
    for match in pattern.finditer(clean_text):
        prop_name = match.group(1)
        assignments.setdefault(prop_name, []).append(match.group(2).strip())
    return assignments


def normalize_assignment_value(value: str) -> str:
    return value.strip().lower()


def has_readonly_marker(assignments: dict[str, list[str]]) -> bool:
    for value in assignments.get("isView", []):
        if normalize_assignment_value(value) in {"true", "1", "'1'", '"1"'}:
            return True
    for value in assignments.get("isEdit", []):
        if normalize_assignment_value(value) == "false":
            return True
    return False


def has_editable_marker(assignments: dict[str, list[str]]) -> bool:
    for value in assignments.get("isView", []):
        if normalize_assignment_value(value) in {"false", "0", "'0'", '"0"'}:
            return True
    for value in assignments.get("isEdit", []):
        if normalize_assignment_value(value) == "true":
            return True
    return False


def is_submit_like_invocation(method_name: str, api_name: str) -> bool:
    haystack = f"{method_name} {api_name}".lower()
    return any(token in haystack for token in ("submit", "save", "add", "update", "edit", "confirm", "commit"))


def split_title_candidates(title_candidates: list[str]) -> dict[str, list[str]]:
    groups = {"add": [], "edit": [], "detail": [], "feedback": [], "other": []}
    for title in title_candidates:
        normalized = title.strip()
        if not normalized:
            continue
        if any(token in normalized for token in ("新增", "新建", "添加", "创建")):
            groups["add"].append(normalized)
            continue
        if any(token in normalized for token in ("编辑", "修改", "更新")):
            groups["edit"].append(normalized)
            continue
        if any(token in normalized for token in ("详情", "查看", "明细")):
            groups["detail"].append(normalized)
            continue
        if any(token in normalized for token in ("反馈", "结果")):
            groups["feedback"].append(normalized)
            continue
        groups["other"].append(normalized)
    return groups


def pick_titles_by_intent(method_name: str, api_name: str, title_candidates: list[str]) -> list[str]:
    if not title_candidates:
        return []

    groups = split_title_candidates(title_candidates)
    haystack = f"{method_name} {api_name}".lower()

    def choose(*bucket_names: str) -> list[str]:
        for bucket_name in bucket_names:
            if groups[bucket_name]:
                return [groups[bucket_name][0]]
        return []

    if any(token in haystack for token in ("feedback", "resultfeed", "result_feedback", "feed_back")):
        picked = choose("feedback", "detail", "edit", "add", "other")
        if picked:
            return picked

    if any(token in haystack for token in ("detail", "view", "print", "baseinfo", "init", "preview", "info", "result")):
        picked = choose("detail", "feedback", "edit", "add", "other")
        if picked:
            return picked

    if any(token in haystack for token in ("delete", "remove", "del")):
        picked = choose("edit", "detail", "feedback", "add", "other")
        if picked:
            return picked

    if any(token in haystack for token in ("update", "edit", "modify")):
        picked = choose("edit", "detail", "add", "feedback", "other")
        if picked:
            return picked

    if any(token in haystack for token in ("add", "save", "submit", "create", "insert")):
        picked = choose("add", "edit", "detail", "feedback", "other")
        if picked:
            return picked

    if any(token in haystack for token in ("list", "page", "query", "search")):
        picked = choose("add", "detail", "edit", "feedback", "other")
        if picked:
            return picked

    return [title_candidates[0]]


def pick_modal_titles_for_submit_context(
    method_context: MethodContext,
    api_name: str,
    all_method_contexts: list[MethodContext],
) -> list[str]:
    if not is_submit_like_invocation(method_context.name, api_name):
        return []

    editable_candidates: list[tuple[int, MethodContext]] = []
    fallback_candidates: list[tuple[int, MethodContext]] = []

    for candidate in all_method_contexts:
        if candidate.name == method_context.name or not candidate.modal_titles:
            continue

        overlap = method_context.state_refs & candidate.state_refs
        if not overlap:
            continue

        score = len(overlap)
        if has_readonly_marker(candidate.assignments):
            fallback_candidates.append((score, candidate))
            continue

        editable_candidates.append((score, candidate))

    chosen_candidates = editable_candidates if editable_candidates else fallback_candidates
    if not chosen_candidates:
        return []

    best_score = max(score for score, _candidate in chosen_candidates)
    titles: list[str] = []
    for score, candidate in chosen_candidates:
        if score != best_score:
            continue
        if editable_candidates and not has_editable_marker(candidate.assignments) and best_score > 0:
            continue
        titles.extend(candidate.modal_titles)

    return unique_texts(titles)


def collect_block_ranges(text: str, start: int = 0, end: int | None = None) -> list[tuple[int, int]]:
    # 收集所有花括号代码块范围，后面会用“接口调用点落在哪个作用域里”来回绑 modalTitle。
    if end is None:
        end = len(text)

    ranges: list[tuple[int, int]] = []
    index = start
    while index < end:
        if text[index] != "{":
            index += 1
            continue
        block_end = find_matching_brace(text, index)
        if block_end == -1 or block_end > end:
            break
        ranges.append((index, block_end))
        ranges.extend(collect_block_ranges(text, index + 1, block_end))
        index = block_end + 1
    return ranges


def pick_modal_title_for_invocation(
    invocation_index: int,
    method_body: str,
    modal_matches: list[tuple[int, int, str]],
    block_ranges: list[tuple[int, int]],
) -> str:
    # 核心规则：
    # 1. 每次接口调用只允许绑定一个 this.modalTitle。
    # 2. 优先取同时包住“接口调用点”和“modalTitle 赋值”的最小代码块。
    # 3. 同一接口如果出现在不同 this.modalTitle 场景里，后续会拆成多行，而不是把所有标题拼到一行。
    candidate_blocks: list[tuple[int, int]] = []
    for block_start, block_end in block_ranges:
        if not (block_start <= invocation_index <= block_end):
            continue
        if any(block_start <= modal_start and modal_end <= block_end for modal_start, modal_end, _title in modal_matches):
            candidate_blocks.append((block_start, block_end))

    if not candidate_blocks:
        return ""

    selected_start, selected_end = min(candidate_blocks, key=lambda item: item[1] - item[0])
    block_modal_matches = [
        item for item in modal_matches
        if selected_start <= item[0] and item[1] <= selected_end
    ]
    if not block_modal_matches:
        return ""

    nearest = min(block_modal_matches, key=lambda item: abs(item[0] - invocation_index))
    return nearest[2]


def extract_method_bodies(script_text: str) -> dict[str, str]:
    clean_text = strip_js_comments(script_text)
    methods_match = re.search(r"\bmethods\s*:\s*{", clean_text)
    if not methods_match:
        return {}

    methods_start = clean_text.find("{", methods_match.end() - 1)
    if methods_start == -1:
        return {}
    methods_end = find_matching_brace(clean_text, methods_start)
    if methods_end == -1:
        return {}

    methods_body = clean_text[methods_start + 1 : methods_end]
    method_bodies: dict[str, str] = {}
    index = 0
    method_pattern = re.compile(
        r"(?:^|[\n,])\s*(?:async\s+)?([A-Za-z_]\w*)\s*\([^)]*\)\s*{"
        r"|(?:^|[\n,])\s*([A-Za-z_]\w*)\s*:\s*(?:async\s+)?function\s*\([^)]*\)\s*{",
        flags=re.M,
    )

    while index < len(methods_body):
        match = method_pattern.search(methods_body, index)
        if not match:
            break
        method_name = match.group(1) or match.group(2)
        brace_start = methods_body.find("{", match.start())
        if brace_start == -1:
            break
        brace_end = find_matching_brace(methods_body, brace_start)
        if brace_end == -1:
            break
        method_bodies[method_name] = methods_body[brace_start : brace_end + 1]
        index = brace_end + 1

    return method_bodies


def build_api_modal_title_map(component_path: Path, api_imports: list[ImportItem]) -> dict[str, list[str]]:
    script_text = extract_script(read_text(component_path))
    method_bodies = extract_method_bodies(script_text)
    endpoint_modal_titles: dict[str, list[str]] = {}
    component_title_candidates = collect_component_title_candidates(component_path)
    method_contexts = [
        MethodContext(
            name=method_name,
            body=method_body,
            modal_titles=extract_modal_titles(method_body),
            state_refs=extract_method_state_refs(method_body),
            assignments=extract_method_assignments(method_body),
        )
        for method_name, method_body in method_bodies.items()
    ]

    for method_context in method_contexts:
        modal_matches = extract_modal_title_matches(method_context.body)
        block_ranges = collect_block_ranges(method_context.body)
        for item in api_imports:
            for match in re.finditer(rf"\b{re.escape(item.local_name)}\s*\(", method_context.body):
                # 按“调用点”逐次匹配 modalTitle，避免把整个组件里所有标题都挂到每条接口后面。
                modal_title = pick_modal_title_for_invocation(
                    match.start(),
                    method_context.body,
                    modal_matches,
                    block_ranges,
                )
                if modal_title:
                    endpoint_modal_titles.setdefault(item.local_name, []).append(modal_title)
                    continue

                # 常见页面会在“打开弹窗的方法”里设置 this.modalTitle，在“提交/保存的方法”里真正调接口。
                # 这里额外用共享表单状态做回退匹配，把对应的 this.modalTitle 绑定到提交接口上。
                fallback_modal_titles = pick_modal_titles_for_submit_context(method_context, item.local_name, method_contexts)
                if fallback_modal_titles:
                    endpoint_modal_titles.setdefault(item.local_name, []).extend(fallback_modal_titles)
                    continue

                endpoint_modal_titles.setdefault(item.local_name, []).append("")

    for key, values in list(endpoint_modal_titles.items()):
        endpoint_modal_titles[key] = list(OrderedDict((value, None) for value in values).keys())

    return endpoint_modal_titles


def update_false_stack(line: str, stack: list[str]) -> None:
    # 先处理结束标签，避免同一行先入栈再无法出栈。
    for end_tag in re.findall(r"</([A-Za-z][\w-]*)>", line):
        if not stack:
            continue
        if end_tag in stack:
            while stack:
                tag = stack.pop()
                if tag == end_tag:
                    break

    for match in re.finditer(r"<([A-Za-z][\w-]*)\b[^>]*\bv-if\s*=\s*['\"]false(?:&&[^'\"]*)?['\"][^>]*>", line):
        tag = match.group(1)
        snippet = match.group(0)
        if snippet.endswith("/>"):
            continue
        stack.append(tag)


def path_matches_prefixes(path: Path, project_root: Path, allowed_prefixes: tuple[str, ...] | None) -> bool:
    if not allowed_prefixes:
        return True
    rel = normalize_rel(path, project_root)
    return any(rel.startswith(prefix) for prefix in allowed_prefixes)


def build_component_tag_map(
    imports: list[ImportItem],
    project_root: Path,
    current_file: Path,
    allowed_prefixes: tuple[str, ...] | None = None,
) -> dict[str, tuple[str, Path]]:
    tag_map: dict[str, tuple[str, Path]] = {}

    for item in imports:
        if item.imported_name != "default":
            continue
        resolved = resolve_import_path(project_root, current_file, item.source)
        if resolved is None:
            continue
        if not path_matches_prefixes(resolved, project_root, allowed_prefixes):
            continue
        tag_map[item.local_name] = (item.local_name, resolved)
        tag_map[to_kebab_case(item.local_name)] = (item.local_name, resolved)
    return tag_map


def collect_used_components(
    template_text: str,
    imports: list[ImportItem],
    project_root: Path,
    current_file: Path,
    allowed_prefixes: tuple[str, ...] | None = None,
) -> list[tuple[str, Path]]:
    tag_map = build_component_tag_map(imports, project_root, current_file, allowed_prefixes=allowed_prefixes)
    false_stack: list[str] = []
    used: OrderedDict[str, Path] = OrderedDict()

    for raw_line in strip_html_comments(template_text).splitlines():
        line = raw_line.strip()
        if not line:
            continue

        update_false_stack(line, false_stack)
        if false_stack:
            continue

        for tag, (local_name, resolved) in tag_map.items():
            if re.search(rf"<{re.escape(tag)}(?=[\s>/]|$)", line):
                used[local_name] = resolved

    return list(used.items())


def infer_module_from_modal_condition(line: str, module_names: Iterable[str]) -> str:
    # Dialog components are often rendered near the end of a page instead of inside the Title block.
    # When their v-if uses a literal modalTitle like "编辑基本信息", attach them back to that module.
    match = re.search(r"modalTitle\s*={2,3}\s*['\"]([^'\"]+)['\"]", line)
    if not match:
        return ""

    modal_title = match.group(1).strip()
    normalized_modal_title = re.sub(r"^(新增|新建|添加|编辑|修改|查看)", "", modal_title)
    for module_name in module_names:
        if not module_name:
            continue
        if module_name in modal_title or module_name in normalized_modal_title:
            return module_name
    return ""


def parse_title_modules(
    page_path: Path,
    project_root: Path,
    allowed_prefixes: tuple[str, ...] | None = ("src/views",),
) -> list[tuple[str, list[Path]]]:
    text = read_text(page_path)
    template = extract_template(text)
    imports = extract_imports(page_path)
    tag_map = build_component_tag_map(imports, project_root, page_path, allowed_prefixes=allowed_prefixes)

    current_title = ""
    false_stack: list[str] = []
    modules: OrderedDict[str, OrderedDict[str, Path]] = OrderedDict()
    pending_component: tuple[str, Path, str, list[str]] | None = None

    for raw_line in strip_html_comments(template).splitlines():
        line = raw_line.strip()
        if not line:
            continue

        update_false_stack(line, false_stack)
        if false_stack:
            continue

        title_match = re.search(r'value-title="([^"]+)"', line)
        if title_match:
            current_title = title_match.group(1).strip()
            modules.setdefault(current_title, OrderedDict())
            continue

        if not current_title:
            continue

        if pending_component is not None:
            pending_title, pending_resolved, pending_first_line, pending_lines = pending_component
            pending_lines.append(line)
            if ">" not in line:
                continue
            # Component conditions often span multiple lines, e.g. the tag is on one line
            # and `v-if="modalTitle === '编辑基本信息'"` is on the next line. Assign the
            # component only after the full tag is collected so it can return to its real module.
            snippet = " ".join(pending_lines)
            target_title = infer_module_from_modal_condition(snippet, modules.keys()) or pending_title
            modules.setdefault(target_title, OrderedDict())[pending_resolved.as_posix()] = pending_resolved
            pending_component = None
            continue

        for tag, (_local_name, resolved) in tag_map.items():
            if re.search(rf"<{re.escape(tag)}(?=[\s>/]|$)", line):
                if ">" not in line:
                    pending_component = (current_title, resolved, line, [line])
                    break
                target_title = infer_module_from_modal_condition(line, modules.keys()) or current_title
                modules.setdefault(target_title, OrderedDict())[resolved.as_posix()] = resolved

    return [(module_name, list(component_map.values())) for module_name, component_map in modules.items()]


def parse_tab_modules(page_path: Path, project_root: Path) -> list[tuple[str, list[Path]]]:
    text = read_text(page_path)
    template = strip_html_comments(extract_template(text))
    imports = extract_imports(page_path)
    tag_map = build_component_tag_map(imports, project_root, page_path, allowed_prefixes=("src/views",))

    tab_name_to_label: dict[str, str] = {}
    modules: OrderedDict[str, OrderedDict[str, Path]] = OrderedDict()

    for label, name in re.findall(r'<el-tab-pane\b[^>]*\blabel="([^"]+)"[^>]*\bname="([^"]+)"[^>]*/?>', template):
        tab_name_to_label[name.strip()] = label.strip()

    false_stack: list[str] = []
    for raw_line in template.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        update_false_stack(line, false_stack)
        if false_stack:
            continue

        state_match = re.search(r"activeName\s*={2,3}\s*['\"]([^'\"]+)['\"]", line)
        tag_match = re.search(r"<([A-Za-z][\w-]*)\b", line)
        if not state_match or not tag_match:
            continue

        tab_name = state_match.group(1).strip()
        module_name = tab_name_to_label.get(tab_name, tab_name)
        tag = tag_match.group(1)
        if tag not in tag_map:
            continue
        resolved = tag_map[tag][1]
        modules.setdefault(module_name, OrderedDict())[resolved.as_posix()] = resolved

    return [(module_name, list(component_map.values())) for module_name, component_map in modules.items()]


def ordered_unique_paths(paths: Iterable[Path]) -> list[Path]:
    unique: OrderedDict[str, Path] = OrderedDict()
    for path in paths:
        unique[path.as_posix()] = path
    return list(unique.values())


def component_business_root(path: Path, project_root: Path) -> Path:
    rel_parts = normalize_rel(path, project_root).split("/")
    if "components" in rel_parts:
        index = rel_parts.index("components")
        if index + 1 < len(rel_parts) and "." not in rel_parts[index + 1]:
            return project_root.joinpath(*rel_parts[: index + 2])
        return project_root.joinpath(*rel_parts[:index])
    if "component" in rel_parts:
        index = rel_parts.index("component")
        if index + 1 < len(rel_parts) and "." not in rel_parts[index + 1]:
            return project_root.joinpath(*rel_parts[: index + 2])
        return project_root.joinpath(*rel_parts[: index + 1])
    return path.parent


def path_is_under_any_root(path: Path, roots: Iterable[Path]) -> bool:
    resolved = path.resolve()
    for root in roots:
        try:
            resolved.relative_to(root.resolve())
            return True
        except ValueError:
            continue
    return False


def expand_component_dependencies(
    component_paths: list[Path],
    project_root: Path,
    allowed_prefixes: tuple[str, ...] | None = ("src/views",),
    respect_business_roots: bool = True,
) -> list[Path]:
    expanded: OrderedDict[str, Path] = OrderedDict()
    pending = ordered_unique_paths(component_paths)
    business_roots = [component_business_root(path, project_root) for path in pending] if respect_business_roots else []

    while pending:
        component_path = pending.pop(0)
        component_key = component_path.as_posix()
        if component_key in expanded:
            continue

        expanded[component_key] = component_path

        # 模块接口不能只看入口组件；新增、编辑、详情常放在页面本地弹窗/子组件里。
        # 这里只继续下钻模板中真实使用、且仍在当前业务目录边界内的本地 src/views 组件，
        # 避免基金出资这类页面把返投、协议签订等跨业务弹窗接口误并入当前模块。
        for child_path in extract_local_components(component_path, project_root, allowed_prefixes=allowed_prefixes):
            if business_roots and not path_is_under_any_root(child_path, business_roots):
                continue
            child_key = child_path.as_posix()
            if child_key not in expanded:
                pending.append(child_path)

    return list(expanded.values())


def find_router_map_entry(project_root: Path, route_key: str) -> tuple[Path, Path]:
    router_dir = project_src(project_root) / "router"
    route_pattern = re.compile(rf"\b{re.escape(route_key)}\s*:\s*_import\(\s*['\"]([^'\"]+)['\"]\s*\)")

    for file_path in router_dir.rglob("*.js"):
        text = strip_js_comments(read_text(file_path))
        match = route_pattern.search(text)
        if not match:
            continue
        entry_path = resolve_router_view_path(project_root, match.group(1))
        if entry_path is None:
            raise FileNotFoundError(f"未能解析 {route_key} 对应视图路径: {match.group(1)}")
        return file_path, entry_path

    raise FileNotFoundError(f"在 src/router 下未找到 {route_key} 对应配置。")


def find_route_page_by_path(project_root: Path, route_path: str) -> tuple[Path, Path, str | None]:
    router_dir = project_src(project_root) / "router"

    for file_path in router_dir.rglob("*.js"):
        text = strip_js_comments(read_text(file_path))
        path_match = re.search(rf"path\s*:\s*['\"]{re.escape(route_path)}['\"]", text)
        if not path_match:
            continue

        section = text[path_match.start() : path_match.start() + 2500]
        component_match = re.search(
            r"component\s*:\s*\(\)\s*=>\s*import\(\s*['\"]@/views/([^'\"]+)['\"]\s*\)",
            section,
        )
        if not component_match:
            continue

        entry_path = resolve_module_path(project_src(project_root) / "views" / component_match.group(1), SOURCE_EXTENSIONS)
        if entry_path is None:
            raise FileNotFoundError(f"未能解析 {route_path} 对应视图路径: {component_match.group(1)}")

        title_match = re.search(r"title\s*:\s*['\"]([^'\"]+)['\"]", section[component_match.end() : component_match.end() + 500])
        route_title = title_match.group(1).strip() if title_match else None
        return file_path, entry_path, route_title

    raise FileNotFoundError(f"在 src/router 下未找到路由 {route_path} 对应配置。")


def find_hold_fund_component(project_root: Path, entry_path: Path) -> Path:
    text = read_text(entry_path)
    template = extract_template(text)
    imports = extract_imports(entry_path)
    used_components = collect_used_components(template, imports, project_root, entry_path)

    for local_name, resolved in used_components:
        if local_name == "holdFund":
            return resolved
    raise FileNotFoundError("在 FundManage 入口页中未找到启用状态的 holdFund 组件。")


def extract_api_imports(path: Path, project_root: Path) -> list[ImportItem]:
    # 前端代码里同时存在 "@/api/..." 和 "../../../../api/..." 两种写法。
    # 二者只要最终解析到 src/api 下，都视为页面真实调用的接口来源。
    return [item for item in extract_imports(path) if resolve_api_path(project_root, item.source, path) is not None]


def collect_used_api_import_names(component_path: Path, api_imports: list[ImportItem]) -> set[str]:
    script_text = extract_script(read_text(component_path))
    code_text = strip_js_comments(strip_import_statements(script_text))
    used_names: set[str] = set()

    for item in api_imports:
        # 只统计 import 后在真实业务代码中再次出现的 API。
        # 如果只出现在 import 花括号里、没有调用或绑定，就视为历史遗留 import，不能输出到接口清单。
        if re.search(rf"(?<![\w$]){re.escape(item.local_name)}(?![\w$])", code_text):
            used_names.add(item.local_name)

    return used_names


def is_explicit_useless_endpoint(endpoint: EndpointRecord) -> bool:
    normalized_path = normalize_backend_path(endpoint.url)
    normalized_method = str(endpoint.method or "").strip().upper() or "UNKNOWN"
    path_segments = {segment for segment in normalized_path.split("/") if segment}

    # 只过滤明确无业务意义的技术端点；不要按“主流程/辅助接口”主观过滤源码里真实调用的接口。
    if path_segments & USELESS_API_PATH_SEGMENTS:
        return True
    # 业务已确认不用或会误导归属的旧接口，统一在这里过滤，避免各场景各写一套特例。
    if (normalized_method, normalized_path) in USELESS_BUSINESS_ENDPOINTS:
        return True
    return False


def extract_local_components(path: Path, project_root: Path, allowed_prefixes: tuple[str, ...] | None = None) -> list[Path]:
    text = read_text(path)
    template = extract_template(text)
    imports = extract_imports(path)
    return [resolved for _local_name, resolved in collect_used_components(template, imports, project_root, path, allowed_prefixes=allowed_prefixes)]


def find_matching_brace(text: str, start_index: int) -> int:
    depth = 0
    for index in range(start_index, len(text)):
        char = text[index]
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return index
    return -1


def build_endpoint_record(function_name: str, body: str, path: Path, line: int, comment_text: str = "") -> EndpointRecord | None:
    url_match = re.search(r"url\s*:\s*([\"'`])(.+?)\1", body, flags=re.S)
    method_match = re.search(r"methods?\s*:\s*([\"'`])(.+?)\1", body, flags=re.S)
    if not url_match:
        return None

    method = method_match.group(2).strip().upper() if method_match else "UNKNOWN"
    url = url_match.group(2).strip()
    return EndpointRecord(
        function_name=function_name,
        method=method,
        url=url,
        interface_name=resolve_interface_name(method, url),
        module_name=resolve_module_name(method, url),
        api_file=path.as_posix(),
        api_line=line,
        comment_text=comment_text,
    )


def iter_export_default_object_methods(text: str) -> Iterable[tuple[str, str, int, str]]:
    for export_match in re.finditer(r"export\s+default\s*{", text):
        object_start = text.find("{", export_match.start())
        if object_start == -1:
            continue
        object_end = find_matching_brace(text, object_start)
        if object_end == -1:
            continue

        object_body = text[object_start + 1 : object_end]
        for method_match in re.finditer(r"(?m)^\s*([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*{", object_body):
            function_name = method_match.group(1)
            body_start = object_start + 1 + object_body.find("{", method_match.start())
            if body_start == -1:
                continue
            body_end = find_matching_brace(text, body_start)
            if body_end == -1 or body_end > object_end:
                continue
            method_start = object_start + 1 + method_match.start()
            line = text[:method_start].count("\n") + 1
            yield function_name, text[body_start : body_end + 1], line, extract_preceding_comment(text, method_start)


def build_api_function_map(path: Path) -> dict[str, EndpointRecord]:
    text = read_text(path)
    results: dict[str, EndpointRecord] = {}

    for match in re.finditer(r"export\s+function\s+([A-Za-z_]\w*)\s*\(", text):
        function_name = match.group(1)
        body_start = text.find("{", match.end())
        if body_start == -1:
            continue
        body_end = find_matching_brace(text, body_start)
        if body_end == -1:
            continue
        body = text[body_start : body_end + 1]

        url_match = re.search(r"url\s*:\s*([\"'`])(.+?)\1", body, flags=re.S)
        method_match = re.search(r"methods?\s*:\s*([\"'`])(.+?)\1", body, flags=re.S)
        if not url_match:
            continue

        line = text[: match.start()].count("\n") + 1
        method = method_match.group(2).strip().upper() if method_match else "UNKNOWN"
        url = url_match.group(2).strip()
        # 接口名只从后端 controller 的 ApiOperation 回填，前端侧不做语义补全。
        results[function_name] = EndpointRecord(
            function_name=function_name,
            method=method,
            url=url,
            interface_name=resolve_interface_name(method, url),
            module_name=resolve_module_name(method, url),
            api_file=path.as_posix(),
            api_line=line,
            comment_text=extract_preceding_comment(text, match.start()),
        )

    for match in re.finditer(r"export\s+const\s+([A-Za-z_]\w*)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>", text):
        function_name = match.group(1)
        if function_name in results:
            continue
        body_start = text.find("{", match.end())
        if body_start == -1:
            continue
        body_end = find_matching_brace(text, body_start)
        if body_end == -1:
            continue
        body = text[body_start : body_end + 1]

        url_match = re.search(r"url\s*:\s*([\"'`])(.+?)\1", body, flags=re.S)
        method_match = re.search(r"methods?\s*:\s*([\"'`])(.+?)\1", body, flags=re.S)
        if not url_match:
            continue

        line = text[: match.start()].count("\n") + 1
        method = method_match.group(2).strip().upper() if method_match else "UNKNOWN"
        url = url_match.group(2).strip()
        # 接口名只从后端 controller 的 ApiOperation 回填，前端侧不做语义补全。
        results[function_name] = EndpointRecord(
            function_name=function_name,
            method=method,
            url=url,
            interface_name=resolve_interface_name(method, url),
            module_name=resolve_module_name(method, url),
            api_file=path.as_posix(),
            api_line=line,
            comment_text=extract_preceding_comment(text, match.start()),
        )

    for function_name, body, line, comment_text in iter_export_default_object_methods(text):
        if function_name in results:
            continue
        endpoint = build_endpoint_record(function_name, body, path, line, comment_text=comment_text)
        if endpoint is not None:
            results[function_name] = endpoint

    return results


def collect_default_import_method_calls(component_path: Path, local_name: str) -> list[str]:
    script_text = extract_script(read_text(component_path))
    code_text = strip_js_comments(strip_import_statements(script_text))
    pattern = re.compile(rf"(?<![\w$]){re.escape(local_name)}\s*\.\s*([A-Za-z_$][\w$]*)\s*\(")
    return list(OrderedDict.fromkeys(match.group(1) for match in pattern.finditer(code_text)))


def collect_component_endpoints(
    component_path: Path,
    project_root: Path,
    api_cache: dict[str, dict[str, EndpointRecord]],
) -> list[ComponentEndpointUsage]:
    endpoints: list[ComponentEndpointUsage] = []
    grouped_endpoints: OrderedDict[str, list[ComponentEndpointUsage]] = OrderedDict()
    api_imports = extract_api_imports(component_path, project_root)
    used_api_names = collect_used_api_import_names(component_path, api_imports)
    endpoint_modal_map = build_api_modal_title_map(component_path, api_imports)

    for item in api_imports:
        if item.local_name not in used_api_names:
            continue
        api_path = resolve_api_path(project_root, item.source, component_path)
        if api_path is None:
            continue
        cache_key = api_path.as_posix()
        if cache_key not in api_cache:
            api_cache[cache_key] = build_api_function_map(api_path)
        endpoint_map = api_cache[cache_key]
        if item.imported_name == "default":
            for function_name in collect_default_import_method_calls(component_path, item.local_name):
                endpoint = endpoint_map.get(function_name)
                if endpoint is None:
                    continue
                if not endpoint.interface_name:
                    # 用户要求只保留已匹配接口名的业务接口；后端 controller 没有匹配到 @ApiOperation(value) 的接口不输出到 Markdown。
                    continue
                if is_explicit_useless_endpoint(endpoint):
                    continue
                modal_titles = endpoint_modal_map.get(function_name, endpoint_modal_map.get(item.local_name, [""]))
                group = grouped_endpoints.setdefault(cache_key, [])
                for modal_title in modal_titles:
                    group.append(ComponentEndpointUsage(endpoint=endpoint, modal_title=modal_title))
            continue
        endpoint = endpoint_map.get(item.imported_name)
        if endpoint is None:
            continue
        if not endpoint.interface_name:
            # 用户要求只保留已匹配接口名的业务接口；
            # 后端 controller 没有匹配到 @ApiOperation(value) 的接口不输出到 Markdown。
            continue
        if is_explicit_useless_endpoint(endpoint):
            continue
        modal_titles = endpoint_modal_map.get(item.local_name, [""])
        group = grouped_endpoints.setdefault(cache_key, [])
        for modal_title in modal_titles:
            group.append(ComponentEndpointUsage(endpoint=endpoint, modal_title=modal_title))

    for group in grouped_endpoints.values():
        # 同一组件中可能把 add/detail/update 写在同一个 import 花括号里；
        # 输出时按 API 源文件里的函数定义行号排序，避免 import 写法打乱源码顺序。
        endpoints.extend(
            sorted(
                group,
                key=lambda usage: (
                    usage.endpoint.api_line,
                    usage.endpoint.function_name,
                    usage.modal_title,
                ),
            )
        )

    return endpoints


def endpoint_identity(endpoint: EndpointRecord) -> tuple[str, str, str, str, int]:
    return (
        endpoint.function_name,
        endpoint.method,
        endpoint.url,
        endpoint.api_file,
        endpoint.api_line,
    )


def iter_project_api_files(project_root: Path) -> Iterable[Path]:
    api_root = project_src(project_root) / "api"
    if not api_root.is_dir():
        return []
    files = [
        path
        for path in api_root.rglob("*")
        if path.is_file() and path.suffix in API_EXTENSIONS
    ]
    return sorted(files, key=lambda item: item.as_posix())


def collect_project_api_endpoints(
    project_root: Path,
    api_cache: dict[str, dict[str, EndpointRecord]],
) -> list[EndpointRecord]:
    cache_key = project_root.as_posix()
    if cache_key in _PROJECT_API_ENDPOINTS_CACHE:
        return _PROJECT_API_ENDPOINTS_CACHE[cache_key]

    endpoints: list[EndpointRecord] = []
    for api_path in iter_project_api_files(project_root):
        api_key = api_path.as_posix()
        if api_key not in api_cache:
            api_cache[api_key] = build_api_function_map(api_path)
        endpoints.extend(api_cache[api_key].values())

    endpoints.sort(key=lambda endpoint: (endpoint.api_file, endpoint.api_line, endpoint.function_name))
    _PROJECT_API_ENDPOINTS_CACHE[cache_key] = endpoints
    return endpoints


def endpoint_match_key(endpoint: EndpointRecord) -> tuple[str, str]:
    return (str(endpoint.method or "").strip().upper(), normalize_backend_path(endpoint.url))


def interface_match_key(item: InterfaceRecord) -> tuple[str, str]:
    return (str(item.method or "").strip().upper(), normalize_backend_path(item.url))


def scenario_interface_keys(results: Iterable[ScenarioResult]) -> set[tuple[str, str]]:
    keys: set[tuple[str, str]] = set()
    for result in results:
        for module in result.modules:
            for item in module.interfaces:
                keys.add(interface_match_key(item))
    return keys


def is_module_auxiliary_endpoint(_module_name: str, _key: tuple[str, str]) -> bool:
    # 保留这个入口是为了让历史调用点语义稳定：这里曾用于隐藏“辅助接口”。
    # 现在 CRUD 冒烟需要这些接口准备数据，所以模块级辅助接口全部放开；
    # 真正无意义的 health/mock/debug 或已确认废弃接口在 is_explicit_useless_endpoint() 里过滤。
    return False


def append_component_file_once(item: InterfaceRecord, component_file: str) -> None:
    if component_file not in item.component_files:
        item.component_files.append(component_file)


def endpoint_module_terms(endpoint: EndpointRecord) -> list[str]:
    terms = extract_module_match_terms(" ".join((endpoint.module_name, endpoint.comment_text, endpoint.interface_name)))
    return unique_texts(terms)


def component_module_text(component_files: list[str], project_root: Path) -> str:
    parts: list[str] = []
    for component_file in component_files:
        component_path = project_root / component_file
        if not component_path.is_file():
            continue
        text = read_text(component_path)
        # 只用真实启用的模板/脚本内容做模块匹配；注释里的旧菜单名不能触发 frontend-url-match 补充。
        parts.append(strip_html_comments(extract_template(text)))
        parts.append(strip_js_comments(extract_script(text)))
    return "\n".join(parts)


def component_module_terms(component_files: list[str], project_root: Path) -> list[str]:
    terms: list[str] = []
    text = component_module_text(component_files, project_root)
    terms.extend(extract_module_match_terms(text))
    return unique_texts(terms)


def score_module_endpoint_match(context: ModuleAssignmentContext, endpoint_terms: list[str]) -> int:
    module_blob = normalize_module_match_text(" ".join(context.terms))
    raw_blob = normalize_module_match_text(context.raw_text)
    score = 0
    for term in endpoint_terms:
        normalized_term = normalize_module_match_text(term)
        if not normalized_term or is_weak_module_match_term(normalized_term):
            continue
        if normalized_term in module_blob:
            score = max(score, len(normalized_term) * 10)
        if normalized_term in raw_blob:
            score = max(score, len(normalized_term) * 10 + 5)
        matched = find_module_match_term(context.terms, [normalized_term])
        if matched:
            score = max(score, len(matched) * 10)
    return score


def strip_controller_module_suffix(value: str) -> str:
    normalized = normalize_controller_module_name(value)
    for suffix in ("相关接口", "数据表接口", "表接口", "信息接口", "接口"):
        if normalized.endswith(suffix) and len(normalized) > len(suffix):
            return normalized[: -len(suffix)]
    return normalized


def module_names_are_compatible(controller_module_name: str, page_module_name: str) -> bool:
    controller_name = normalize_controller_module_name(controller_module_name)
    page_name = normalize_module_match_text(page_module_name)
    if not controller_name or not page_name:
        return False
    if controller_name == page_name:
        return True
    stripped_controller_name = strip_controller_module_suffix(controller_name)
    if stripped_controller_name == page_name:
        return True
    return (
        len(page_name) >= 3
        and len(stripped_controller_name) >= 3
        and page_name in stripped_controller_name
    )


def build_module_assignment_contexts(page_results: list[ScenarioResult], project_root: Path) -> list[ModuleAssignmentContext]:
    contexts: list[ModuleAssignmentContext] = []
    for result_index, result in enumerate(page_results):
        for module_index, module in enumerate(result.modules):
            context = ModuleAssignmentContext(
                module_name=module.module_name,
                component_files=[],
                terms=extract_module_match_terms(module.module_name),
                result_index=result_index,
                module_index=module_index,
            )
            for component_file in module.component_files:
                if component_file not in context.component_files:
                    context.component_files.append(component_file)
            for item in module.interfaces:
                context.endpoint_keys.add(interface_match_key(item))
            contexts.append(context)

    for context in contexts:
        context.raw_text = component_module_text(context.component_files, project_root)
        context.terms = unique_texts(context.terms + extract_module_match_terms(context.raw_text))
    return contexts


def find_endpoint_module_contexts(
    endpoint: EndpointRecord,
    contexts: list[ModuleAssignmentContext],
) -> list[ModuleAssignmentContext]:
    exact_contexts = [
        context
        for context in contexts
        if module_names_are_compatible(endpoint.module_name, context.module_name)
    ]
    if endpoint.module_name:
        return exact_contexts

    endpoint_terms = endpoint_module_terms(endpoint)
    if not endpoint_terms:
        return []

    scored_contexts = [
        (score_module_endpoint_match(context, endpoint_terms), context)
        for context in contexts
    ]
    best_score = max((score for score, _context in scored_contexts), default=0)
    if best_score <= 0:
        return []
    return [
        context
        for score, context in scored_contexts
        if score == best_score
    ]


def find_endpoint_parent_contexts(
    endpoint: EndpointRecord,
    contexts: list[ModuleAssignmentContext],
) -> list[ModuleAssignmentContext]:
    controller_name = normalize_controller_module_name(endpoint.module_name)
    stripped_controller_name = strip_controller_module_suffix(controller_name)
    candidates = [
        candidate
        for candidate in unique_texts([controller_name, stripped_controller_name])
        if not is_generic_frontend_module_name(candidate)
    ]
    if not candidates:
        return []

    matched_contexts: list[ModuleAssignmentContext] = []
    for context in contexts:
        raw_blob = normalize_module_match_text(context.raw_text)
        term_blob = normalize_module_match_text(" ".join(context.terms))
        if any(candidate and (candidate in raw_blob or candidate in term_blob) for candidate in candidates):
            matched_contexts.append(context)
    return matched_contexts


def find_endpoint_override_contexts(
    endpoint: EndpointRecord,
    contexts: list[ModuleAssignmentContext],
) -> list[ModuleAssignmentContext]:
    target_modules = FRONTEND_URL_ENDPOINT_PAGE_MODULE_OVERRIDES.get(endpoint_match_key(endpoint), ())
    if not target_modules:
        return []
    target_module_names = {normalize_module_match_text(module_name) for module_name in target_modules}
    context_terms = [
        normalize_module_match_text(term)
        for term in FRONTEND_URL_ENDPOINT_CONTEXT_TERMS.get(endpoint_match_key(endpoint), ())
    ]
    matched_contexts: list[ModuleAssignmentContext] = []
    target_contexts: list[ModuleAssignmentContext] = []
    for context in contexts:
        if normalize_module_match_text(context.module_name) not in target_module_names:
            continue
        target_contexts.append(context)
        raw_blob = normalize_module_match_text(context.raw_text)
        if context_terms and not any(term and term in raw_blob for term in context_terms):
            continue
        matched_contexts.append(context)
    # 已确认的回挂规则不能因为上下文词没有被静态扫描到而退回旧后端 tag；
    # 上下文词只用于缩小范围，目标 UI 模块本身仍是最终兜底。
    return matched_contexts or target_contexts


def forced_page_module_targets(endpoint: EndpointRecord, page_results: list[ScenarioResult]) -> list[tuple[int, str, int]]:
    controller_module = strip_controller_module_suffix(endpoint.module_name) or endpoint.module_name
    normalized_controller_module = normalize_module_match_text(controller_module)
    target_rules = FORCED_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE.get(normalized_controller_module, ())
    if not target_rules:
        return []

    targets: list[tuple[int, str, int]] = []
    for result_index, result in enumerate(page_results):
        for rule in target_rules:
            if result.scenario != rule["scenario"]:
                continue
            module_name = str(rule["module_name"])
            insert_after_name = normalize_module_match_text(rule.get("insert_after", ""))
            insert_after = len(result.modules) - 1
            if insert_after_name:
                for module_index, module in enumerate(result.modules):
                    if normalize_module_match_text(module.module_name) == insert_after_name:
                        insert_after = module_index
                        break
            targets.append((result_index, module_name, insert_after))
    return targets


def backend_only_page_module_targets(route: ControllerEndpointRecord, page_results: list[ScenarioResult]) -> list[tuple[int, str, int]]:
    controller_module = strip_controller_module_suffix(route.module_name) or route.module_name
    normalized_controller_module = normalize_module_match_text(controller_module)
    target_rules = list(BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_MODULE.get(normalized_controller_module, ()))
    controller_name = Path(route.api_file).stem if route.api_file else ""
    if controller_name:
        # 少数新接口控制器没有类级 @Api(tags)，但业务菜单已确认存在。
        # 这种情况用 Controller 类名补回动态菜单模块，避免因为缺 tag 漏掉接口。
        target_rules.extend(BACKEND_ONLY_PAGE_MODULE_TARGETS_BY_CONTROLLER_NAME.get(controller_name, ()))
    if not target_rules:
        return []

    targets: list[tuple[int, str, int]] = []
    for result_index, result in enumerate(page_results):
        for rule in target_rules:
            if result.scenario != rule["scenario"]:
                continue
            module_name = str(rule["module_name"])
            insert_after_name = normalize_module_match_text(rule.get("insert_after", ""))
            insert_after = len(result.modules) - 1
            if insert_after_name:
                for module_index, module in enumerate(result.modules):
                    if normalize_module_match_text(module.module_name) == insert_after_name:
                        insert_after = module_index
                        break
            targets.append((result_index, module_name, insert_after))
    return targets


def controller_route_match_key(route: ControllerEndpointRecord) -> tuple[str, str]:
    return (str(route.method or "").strip().upper(), route.path)


def controller_route_to_endpoint(route: ControllerEndpointRecord) -> EndpointRecord:
    return EndpointRecord(
        function_name=route.function_name or "controller",
        method=route.method,
        url=route.raw_path or route.path,
        interface_name=route.interface_name,
        module_name=route.module_name,
        api_file=route.api_file,
        api_line=route.api_line,
        comment_text="backend-only dynamic menu supplement",
    )


def append_backend_only_page_modules(
    project_root: Path,
    page_results: list[ScenarioResult],
    frontend_endpoint_by_key: dict[tuple[str, str], EndpointRecord],
    page_additions: set[tuple[int, str, tuple[str, str]]],
) -> None:
    for route in collect_controller_api_routes():
        if not route.interface_name:
            continue
        # 如果前端 src/api 已经有同一个 method + path，用前端记录追加到页面模块；
        # 只有前端没有定义时，才用后端 controller 直补动态菜单模块。
        endpoint = frontend_endpoint_by_key.get(controller_route_match_key(route)) or controller_route_to_endpoint(route)
        for result_index, target_module_name, insert_after in backend_only_page_module_targets(route, page_results):
            addition_key = (result_index, target_module_name, endpoint_match_key(endpoint))
            if addition_key in page_additions:
                continue
            append_frontend_url_match_to_page_result_module(
                page_results[result_index],
                target_module_name,
                endpoint,
                project_root,
                seed_component_files=[],
                insert_after=insert_after,
            )
            page_additions.add(addition_key)


def add_frontend_url_match_interface(
    modules: OrderedDict[str, ModuleRecord],
    module_name: str,
    endpoint: EndpointRecord,
    project_root: Path,
) -> None:
    key = endpoint_match_key(endpoint)
    if is_module_auxiliary_endpoint(module_name, key):
        return

    module = modules.setdefault(module_name, ModuleRecord(module_name=module_name))
    api_rel = display_source_path(endpoint.api_file, project_root)
    if api_rel not in module.component_files:
        module.component_files.append(api_rel)

    # 同一个二级模块内按 method + 归一化 path 去重；跨二级模块、跨页面仍保留。
    for item in module.interfaces:
        if interface_match_key(item) == key:
            append_component_file_once(item, api_rel)
            return

    module.interfaces.append(
        InterfaceRecord(
            function_name=endpoint.function_name,
            method=endpoint.method,
            url=endpoint.url,
            interface_name=endpoint.interface_name,
            module_name=endpoint.module_name,
            api_file=api_rel,
            api_line=endpoint.api_line,
            component_files=[api_rel],
        )
    )


def append_frontend_url_match_to_page_module(
    module: ModuleRecord,
    endpoint: EndpointRecord,
    project_root: Path,
) -> None:
    key = endpoint_match_key(endpoint)
    if is_module_auxiliary_endpoint(module.module_name, key):
        return

    api_rel = display_source_path(endpoint.api_file, project_root)
    if api_rel not in module.component_files:
        module.component_files.append(api_rel)

    # 同一二级模块里只保留一条相同 method + path；不同页面/模块的重复仍由各自模块保留。
    for item in module.interfaces:
        if interface_match_key(item) == key:
            append_component_file_once(item, api_rel)
            return

    module.interfaces.append(
        InterfaceRecord(
            function_name=endpoint.function_name,
            method=endpoint.method,
            url=endpoint.url,
            interface_name=endpoint.interface_name,
            module_name=endpoint.module_name,
            api_file=api_rel,
            api_line=endpoint.api_line,
            component_files=[api_rel],
        )
    )


def append_frontend_url_match_to_page_result_module(
    result: ScenarioResult,
    module_name: str,
    endpoint: EndpointRecord,
    project_root: Path,
    seed_component_files: list[str],
    insert_after: int,
) -> ModuleRecord:
    for module in result.modules:
        if normalize_module_match_text(module.module_name) == normalize_module_match_text(module_name):
            break
    else:
        module = ModuleRecord(module_name=module_name)
        for component_file in seed_component_files:
            if component_file not in module.component_files:
                module.component_files.append(component_file)
        insert_at = min(max(insert_after + 1, 0), len(result.modules))
        result.modules.insert(insert_at, module)

    append_frontend_url_match_to_page_module(module, endpoint, project_root)
    return module


def build_frontend_url_match_modules(
    project_root: Path,
    api_cache: dict[str, dict[str, EndpointRecord]],
    page_results: list[ScenarioResult],
    append_to_page_results: bool = False,
) -> list[ModuleRecord]:
    contexts = build_module_assignment_contexts(page_results, project_root)
    modules: OrderedDict[str, ModuleRecord] = OrderedDict()
    page_additions: set[tuple[int, str, tuple[str, str]]] = set()
    frontend_endpoints = collect_project_api_endpoints(project_root, api_cache)
    frontend_endpoint_by_key: dict[tuple[str, str], EndpointRecord] = {}
    for endpoint in frontend_endpoints:
        if endpoint.interface_name and not is_explicit_useless_endpoint(endpoint):
            frontend_endpoint_by_key.setdefault(endpoint_match_key(endpoint), endpoint)

    for endpoint in frontend_endpoints:
        if not endpoint.interface_name or is_explicit_useless_endpoint(endpoint):
            continue

        # 后端 tag 只用于匹配补充接口；独立补充清单里去掉“接口/表接口”等后缀，
        # 页面清单里的最终二级模块名仍优先使用 Title/value-title、tab label 等 UI 名称。
        if endpoint.module_name:
            fallback_module_name = strip_controller_module_suffix(endpoint.module_name) or endpoint.module_name
            if not is_generic_frontend_module_name(fallback_module_name):
                add_frontend_url_match_interface(
                    modules,
                    fallback_module_name,
                    endpoint,
                    project_root,
                )

        if append_to_page_results:
            for result_index, target_module_name, insert_after in forced_page_module_targets(endpoint, page_results):
                addition_key = (result_index, target_module_name, endpoint_match_key(endpoint))
                if addition_key in page_additions:
                    continue
                if is_module_auxiliary_endpoint(target_module_name, endpoint_match_key(endpoint)):
                    continue
                append_frontend_url_match_to_page_result_module(
                    page_results[result_index],
                    target_module_name,
                    endpoint,
                    project_root,
                    seed_component_files=[],
                    insert_after=insert_after,
                )
                page_additions.add(addition_key)

        # 已人工确认的 method + path 回挂规则优先于后端 tag。
        # 例如 backfill 接口的 controller tag 可能命中“决策备案”，但前端真实页面语义是“返投项目”。
        matched_contexts = find_endpoint_override_contexts(endpoint, contexts)
        if not matched_contexts:
            matched_contexts = find_endpoint_module_contexts(endpoint, contexts)
        if endpoint.module_name and not matched_contexts:
            matched_contexts = find_endpoint_parent_contexts(endpoint, contexts)
        for context in matched_contexts:
            if append_to_page_results and context.result_index >= 0 and context.module_index >= 0:
                target_module_name = context.module_name
                if endpoint.module_name and not module_names_are_compatible(endpoint.module_name, context.module_name):
                    target_module_name = frontend_url_page_module_name(endpoint, context)
                addition_key = (context.result_index, target_module_name, endpoint_match_key(endpoint))
                if addition_key not in page_additions:
                    if is_module_auxiliary_endpoint(target_module_name, endpoint_match_key(endpoint)):
                        continue
                    if target_module_name == context.module_name:
                        append_frontend_url_match_to_page_module(
                            page_results[context.result_index].modules[context.module_index],
                            endpoint,
                            project_root,
                        )
                    else:
                        append_frontend_url_match_to_page_result_module(
                            page_results[context.result_index],
                            target_module_name,
                            endpoint,
                            project_root,
                            seed_component_files=context.component_files,
                            insert_after=context.module_index,
                        )
                    page_additions.add(addition_key)
            if not endpoint.module_name or is_generic_frontend_module_name(endpoint.module_name):
                add_frontend_url_match_interface(modules, context.module_name, endpoint, project_root)

    if append_to_page_results:
        append_backend_only_page_modules(
            project_root,
            page_results,
            frontend_endpoint_by_key,
            page_additions,
        )

    page_interface_keys = scenario_interface_keys(page_results)
    frontend_seen_keys: set[tuple[str, str]] = set()
    for module in modules.values():
        filtered_items: list[InterfaceRecord] = []
        for item in module.interfaces:
            key = interface_match_key(item)
            if key in page_interface_keys or key in frontend_seen_keys:
                continue
            frontend_seen_keys.add(key)
            filtered_items.append(item)
        module.interfaces = filtered_items

    return [module for module in modules.values() if module.interfaces]


def merge_module_interfaces(
    module_name: str,
    component_paths: list[Path],
    project_root: Path,
    api_cache: dict[str, dict[str, EndpointRecord]],
) -> ModuleRecord:
    module = ModuleRecord(module_name=module_name)
    interface_map: OrderedDict[str, InterfaceRecord] = OrderedDict()
    component_title_map: dict[str, list[str]] = {}
    module_title_candidates: list[str] = []
    expanded_component_paths = expand_component_dependencies(component_paths, project_root)

    for component_path in expanded_component_paths:
        component_rel = normalize_rel(component_path, project_root)
        title_candidates = collect_component_title_candidates(component_path)
        component_title_map[component_rel] = title_candidates
        module_title_candidates.extend(title_candidates)

    module_title_candidates = unique_texts(module_title_candidates)

    for component_path in expanded_component_paths:
        component_rel = normalize_rel(component_path, project_root)
        if component_rel not in module.component_files:
            module.component_files.append(component_rel)

        for usage in collect_component_endpoints(component_path, project_root, api_cache):
            endpoint = usage.endpoint
            modal_title = usage.modal_title
            # 二级模块内重复接口只保留首次出现的定义；同一接口在不同二级模块里仍会各自输出。
            key = endpoint_match_key(endpoint)
            if is_module_auxiliary_endpoint(module_name, key):
                continue
            if key not in interface_map:
                interface_map[key] = InterfaceRecord(
                    function_name=endpoint.function_name,
                    method=endpoint.method,
                    url=endpoint.url,
                    interface_name=endpoint.interface_name,
                    module_name=endpoint.module_name,
                    api_file=normalize_rel(Path(endpoint.api_file), project_root),
                    api_line=endpoint.api_line,
                    component_files=[],
                    modal_title=modal_title,
                )
            append_component_file_once(interface_map[key], component_rel)

    module.interfaces = list(interface_map.values())
    return module


def scenario_primary_module_name(scenario: str, fallback_title: str = "") -> str:
    return PRIMARY_MODULE_BY_SCENARIO.get(scenario, fallback_title)


def result_primary_module_name(result: ScenarioResult) -> str:
    return result.primary_module_name or scenario_primary_module_name(result.scenario, result.title)


def lookup_module_alias(module_name: str, alias_map: dict[str, str]) -> str:
    normalized_name = normalize_module_match_text(module_name)
    for source_name, target_name in alias_map.items():
        if normalize_module_match_text(source_name) == normalized_name:
            return target_name
    return ""


def standardize_module_name(scenario: str, module_name: str) -> str:
    """Map page display aliases to the confirmed business module name.

    The frontend often mixes Title text, moduleList keys, tab labels and modal
    titles for the same business area. Keep the mapping at output level so both
    direct page scans and frontend-url-match additions are normalized together.
    """
    name = str(module_name or "").strip()
    if not name:
        return name
    alias = lookup_module_alias(name, MODULE_NAME_ALIASES_BY_SCENARIO.get(scenario, {}))
    return alias or name


def standardize_module_names(scenario: str, module_name: str) -> list[str]:
    expansion_map = MODULE_NAME_EXPANSIONS_BY_SCENARIO.get(scenario, {})
    normalized_name = normalize_module_match_text(module_name)
    for source_name, target_names in expansion_map.items():
        if normalize_module_match_text(source_name) == normalized_name:
            return list(target_names)
    return [standardize_module_name(scenario, module_name)]


def clone_interface_record(item: InterfaceRecord) -> InterfaceRecord:
    return replace(item, component_files=list(item.component_files))


def clone_module_record(module: ModuleRecord, module_name: str) -> ModuleRecord:
    return ModuleRecord(
        module_name=module_name,
        component_files=list(module.component_files),
        interfaces=[clone_interface_record(item) for item in module.interfaces],
    )


def merge_interface_once(target: ModuleRecord, item: InterfaceRecord) -> None:
    key = interface_match_key(item)
    for existing in target.interfaces:
        if interface_match_key(existing) == key:
            for component_file in item.component_files:
                append_component_file_once(existing, component_file)
            return
    target.interfaces.append(item)


def normalize_result_module_names(result: ScenarioResult) -> ScenarioResult:
    # 输出前统一二级模块名；如果多个标题映射到同一真实模块，按首次出现位置合并。
    merged: OrderedDict[str, ModuleRecord] = OrderedDict()
    for module in result.modules:
        for target_name in standardize_module_names(result.scenario, module.module_name):
            target = merged.setdefault(target_name, ModuleRecord(module_name=target_name))
            for component_file in module.component_files:
                if component_file not in target.component_files:
                    target.component_files.append(component_file)
            for item in module.interfaces:
                merge_interface_once(target, clone_interface_record(item))

    modules = list(merged.values())
    module_by_name = {normalize_module_match_text(module.module_name): module for module in modules}
    for source_name, target_names in MODULE_CLONES_BY_SCENARIO.get(result.scenario, {}).items():
        source = module_by_name.get(normalize_module_match_text(source_name))
        if source is None:
            continue
        for target_name in target_names:
            target_key = normalize_module_match_text(target_name)
            if target_key in module_by_name:
                continue
            cloned = clone_module_record(source, target_name)
            modules.append(cloned)
            module_by_name[target_key] = cloned

    allowlist = MODULE_ALLOWLIST_BY_SCENARIO.get(result.scenario, ())
    if allowlist:
        allowed = {normalize_module_match_text(name) for name in allowlist}
        modules = [module for module in modules if normalize_module_match_text(module.module_name) in allowed]

    order = MODULE_ORDER_BY_SCENARIO.get(result.scenario, ())
    if order:
        order_index = {normalize_module_match_text(name): index for index, name in enumerate(order)}
        original_index = {id(module): index for index, module in enumerate(modules)}
        modules.sort(
            key=lambda module: (
                order_index.get(normalize_module_match_text(module.module_name), len(order_index)),
                original_index[id(module)],
            )
        )
    result.modules = modules
    return result


def build_markdown_primary_heading(result: ScenarioResult) -> str:
    primary_module = result_primary_module_name(result)
    if result.title and result.title != primary_module:
        return f"{primary_module}（{result.title}）"
    return primary_module


def frontend_url_page_module_name(endpoint: EndpointRecord, context: ModuleAssignmentContext) -> str:
    if is_generic_frontend_module_name(endpoint.module_name):
        return context.module_name
    controller_name = normalize_controller_module_name(endpoint.module_name)
    stripped_controller_name = strip_controller_module_suffix(controller_name)
    candidates = unique_texts([stripped_controller_name, controller_name])
    raw_blob = normalize_module_match_text(context.raw_text)
    term_blob = normalize_module_match_text(" ".join(context.terms))
    for candidate in candidates:
        if is_generic_frontend_module_name(candidate):
            continue
        if candidate and (candidate in raw_blob or candidate in term_blob):
            return candidate
    return context.module_name


def build_page_component_chain(
    page_path: Path,
    project_root: Path,
    *,
    include_page_self: bool,
    allowed_prefixes: tuple[str, ...] | None = ("src/views",),
) -> list[Path]:
    paths: list[Path] = []
    if include_page_self:
        paths.append(page_path)
    paths.extend(extract_local_components(page_path, project_root, allowed_prefixes=allowed_prefixes))
    return ordered_unique_paths(paths)


def login_interface_name(endpoint: EndpointRecord) -> str:
    return endpoint.interface_name or LOGIN_INTERFACE_NAME_OVERRIDES.get(endpoint_match_key(endpoint), "")


def find_api_function_line(path: Path, function_name: str) -> int:
    text = read_text(path)
    patterns = (
        rf"export\s+function\s+{re.escape(function_name)}\s*\(",
        rf"export\s+const\s+{re.escape(function_name)}\s*=",
    )
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return text[: match.start()].count("\n") + 1
    return 0


def add_login_interface(
    module: ModuleRecord,
    interface_map: OrderedDict[tuple[str, str], InterfaceRecord],
    endpoint: EndpointRecord,
    project_root: Path,
    source_files: Iterable[str],
    *,
    method_override: str = "",
    url_override: str = "",
    name_override: str = "",
) -> None:
    method = (method_override or endpoint.method or "UNKNOWN").strip().upper()
    url = (url_override or endpoint.url or "").strip()
    normalized_endpoint = replace(endpoint, method=method, url=url)
    interface_name = name_override or login_interface_name(normalized_endpoint)
    if not interface_name or is_explicit_useless_endpoint(normalized_endpoint):
        return

    key = endpoint_match_key(normalized_endpoint)
    if key not in interface_map:
        interface_map[key] = InterfaceRecord(
            function_name=endpoint.function_name,
            method=method,
            url=url,
            interface_name=interface_name,
            module_name=endpoint.module_name,
            api_file=display_source_path(endpoint.api_file, project_root),
            api_line=endpoint.api_line,
            component_files=[],
        )

    for source_file in source_files:
        source_path = project_root / source_file
        if source_path.is_file():
            append_component_file_once(interface_map[key], source_file)


def analyze_login(project_root: Path) -> ScenarioResult:
    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    module = ModuleRecord(module_name="登录")
    interface_map: OrderedDict[tuple[str, str], InterfaceRecord] = OrderedDict()
    entry_candidates = [
        project_src(project_root) / "api" / "user.js",
        project_src(project_root) / "store" / "modules" / "user.js",
        project_src(project_root) / "permission.js",
        project_src(project_root) / "api" / "ei-web" / "common.js",
    ]

    for entry_path in entry_candidates:
        if entry_path.is_file():
            module.component_files.append(normalize_rel(entry_path, project_root))

    for api_source, function_name, source_files in LOGIN_ENDPOINT_SPECS:
        api_path = resolve_api_path(project_root, api_source)
        if api_path is None:
            continue
        cache_key = api_path.as_posix()
        if cache_key not in api_cache:
            api_cache[cache_key] = build_api_function_map(api_path)
        dynamic_override = LOGIN_DYNAMIC_ENDPOINT_OVERRIDES.get((api_source, function_name), ())
        if dynamic_override:
            method_override, url_override, name_override = dynamic_override
        else:
            method_override, url_override, name_override = "", "", ""

        endpoint = api_cache[cache_key].get(function_name)
        if endpoint is None and dynamic_override:
            endpoint = EndpointRecord(
                function_name=function_name,
                method=method_override,
                url=url_override,
                interface_name=name_override,
                module_name="",
                api_file=api_path.as_posix(),
                api_line=find_api_function_line(api_path, function_name),
            )
        if endpoint is None:
            continue

        add_login_interface(
            module,
            interface_map,
            endpoint,
            project_root,
            source_files,
            method_override=method_override,
            url_override=url_override,
            name_override=name_override,
        )

    module.interfaces = list(interface_map.values())
    return ScenarioResult(
        scenario="login",
        title="登录页面接口清单",
        notes=[
            "登录页入口在当前 ei-view 中主要由 src/store/modules/user.js 和 src/permission.js 承接，实际登录页会跳转到 /uim-view/#/login。",
            "登录/UIM 认证端点在当前 HZZB 后端源码中没有对应 controller 时，使用前端 API 函数和注释维护固定接口名；能匹配到后端 @ApiOperation(value) 的端点仍优先使用后端接口名。",
            "动态权限接口 getAction(url) 按登录初始化中真实使用的 /service/getUserFuncPerm 归入登录模块。",
        ],
        entry_files=[normalize_rel(path, project_root) for path in entry_candidates if path.is_file()],
        modules=[module],
        primary_module_name=scenario_primary_module_name("login"),
    )


def analyze_add_fund(project_root: Path) -> ScenarioResult:
    router_file, entry_path = find_router_map_entry(project_root, "FundManage")
    hold_fund_path = find_hold_fund_component(project_root, entry_path)

    add_dialog_path: Path | None = None
    for item in extract_imports(hold_fund_path):
        if item.local_name == "AddDialog" and item.imported_name == "default":
            add_dialog_path = resolve_import_path(project_root, hold_fund_path, item.source)
            break

    if add_dialog_path is None:
        raise FileNotFoundError("在 holdFund 组件中未找到 AddDialog 组件。")

    component_chain = [add_dialog_path]
    for child_path in extract_local_components(add_dialog_path, project_root):
        if child_path not in component_chain:
            component_chain.append(child_path)

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    module = merge_module_interfaces("新增基金", component_chain, project_root, api_cache)

    return ScenarioResult(
        scenario="add-fund",
        title="新增基金接口清单",
        notes=[
            "按固定链路追踪：router/FundManage -> entryPage.vue -> holdFund(index.vue) -> AddDialog -> FormPage。",
            "新增基金场景默认额外下钻 AddDialog 直接引用的本地表单组件一层。",
        ],
        entry_files=[
            normalize_rel(router_file, project_root),
            normalize_rel(entry_path, project_root),
            normalize_rel(hold_fund_path, project_root),
            normalize_rel(add_dialog_path, project_root),
        ],
        modules=[module],
        primary_module_name=scenario_primary_module_name("add-fund"),
    )


def analyze_fund_detail(project_root: Path) -> ScenarioResult:
    page_path = project_src(project_root) / "views" / "fundPlat" / "dueDiligence" / "index.vue"
    if not page_path.is_file():
        raise FileNotFoundError(f"未找到基金详情页面: {page_path}")

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    modules: list[ModuleRecord] = []

    for module_name, component_paths in parse_title_modules(page_path, project_root, allowed_prefixes=("src/views/fundPlat",)):
        modules.append(merge_module_interfaces(module_name, component_paths, project_root, api_cache))

    return ScenarioResult(
        scenario="fund-detail",
        title="基金详情接口清单",
        notes=[
            "仅统计 dueDiligence/index.vue 中未注释、且路径位于 src/views/fundPlat 的组件。",
            "一级模块固定归到基金管理；二级模块使用页面 Title/value-title，接口名仍取后端 @ApiOperation(value)。",
            "默认只统计对应组件文件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入，不递归其子组件。",
        ],
        entry_files=[normalize_rel(page_path, project_root)],
        modules=modules,
        primary_module_name=scenario_primary_module_name("fund-detail"),
    )


def analyze_tzzjj_detail(project_root: Path) -> ScenarioResult:
    router_file, entry_path, route_title = find_route_page_by_path(project_root, "/tzzjjDetail")
    raw_modules = parse_title_modules(entry_path, project_root, allowed_prefixes=("src/views",))
    if not raw_modules:
        raise ValueError("未能从 tzzjjDetail 页面识别到 Title/value-title 模块。")

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    modules = [merge_module_interfaces(module_name, component_paths, project_root, api_cache) for module_name, component_paths in raw_modules]

    display_title = route_title or "tzzjjDetail"
    return ScenarioResult(
        scenario="tzzjj-detail",
        title=f"{display_title}接口清单",
        notes=[
            "页面入口来自 src/router 中的 /tzzjjDetail 路由，实际页面为 src/views/fundPlat/tzzjjDetail/index.vue。",
            "一级模块固定归到基金管理；二级模块使用页面 Title/value-title 或 modalTitle 定位出的业务标题。",
            "接口匹配仍以前端 @/api URL 能否在后端 controller 中找到为准，匹配不到后端的接口不输出。",
        ],
        entry_files=[normalize_rel(router_file, project_root), normalize_rel(entry_path, project_root)],
        modules=modules,
        primary_module_name=scenario_primary_module_name("tzzjj-detail"),
    )


def analyze_frontend_url_match(
    project_root: Path,
    page_results: list[ScenarioResult] | None = None,
    append_to_page_results: bool = False,
) -> ScenarioResult:
    if page_results is None:
        page_results = collect_page_results(project_root)

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    modules = build_frontend_url_match_modules(
        project_root,
        api_cache,
        page_results,
        append_to_page_results=append_to_page_results,
    )

    return ScenarioResult(
        scenario="frontend-url-match",
        title="前端URL后端匹配接口清单",
        notes=[
            "扫描 src/api 下所有前端接口定义，按 method + URL 归一化后匹配后端 controller。",
            "URL 归一化会去掉 `${api.urlApi}`、query 参数和模板变量；method 不确定时，如果后端路径唯一也视为匹配成功。",
            "只有能在后端 @RequestMapping/GetMapping/PostMapping 等路径中找到，并且能回填 @ApiOperation(value) 的接口会输出。",
            "后端 @Api(tags) 只用于匹配和补充定位；能定位到页面时，追加到对应一级模块和页面二级模块中。",
        ],
        entry_files=["src/api"],
        modules=modules,
        primary_module_name=scenario_primary_module_name("frontend-url-match"),
    )


def analyze_pre_project(project_root: Path) -> ScenarioResult:
    router_file, entry_path = find_router_map_entry(project_root, "PreProject")
    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    component_paths = build_page_component_chain(entry_path, project_root, include_page_self=True)
    module = merge_module_interfaces("PreProject", component_paths, project_root, api_cache)

    return ScenarioResult(
        scenario="pre-project",
        title="PreProject 接口清单",
        notes=[
            "入口页来自 routerMap 里的 PreProject -> ResourcePool/index。",
            "页面本身没有 Title/value-title；一级模块归到项目管理，二级模块使用路由/页面定位名 PreProject。",
            "接口统计范围为入口页自身，以及模板里实际启用、且位于 src/views 下的直接 import 组件。",
        ],
        entry_files=[normalize_rel(router_file, project_root), normalize_rel(entry_path, project_root)],
        modules=[module],
        primary_module_name=scenario_primary_module_name("pre-project"),
    )


def analyze_project_manage(project_root: Path) -> ScenarioResult:
    router_file, entry_path = find_router_map_entry(project_root, "ProjectManage")
    raw_modules = parse_tab_modules(entry_path, project_root)
    if not raw_modules:
        raise ValueError("未能从 ProjectManage 页面识别到 tab 模块。")

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    modules = [merge_module_interfaces(module_name, component_paths, project_root, api_cache) for module_name, component_paths in raw_modules]

    return ScenarioResult(
        scenario="project-manage",
        title="ProjectManage 接口清单",
        notes=[
            "入口页来自 routerMap 里的 ProjectManage -> projPart/projList/tab。",
            "一级模块归到项目管理；二级模块使用 el-tab-pane 的 label。",
            "默认只统计 tab 对应页面组件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入，不递归其子组件。",
        ],
        entry_files=[normalize_rel(router_file, project_root), normalize_rel(entry_path, project_root)],
        modules=modules,
        primary_module_name=scenario_primary_module_name("project-manage"),
    )


def analyze_proj_detail(project_root: Path) -> ScenarioResult:
    router_file, entry_path, route_title = find_route_page_by_path(project_root, "/projDetail")
    raw_modules = parse_title_modules(entry_path, project_root, allowed_prefixes=("src/views",))
    if not raw_modules:
        raise ValueError("未能从 projDetail 页面识别到 Title/value-title 模块。")

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    modules = [merge_module_interfaces(module_name, component_paths, project_root, api_cache) for module_name, component_paths in raw_modules]

    display_title = route_title or "projDetail"
    return ScenarioResult(
        scenario="proj-detail",
        title=f"{display_title}详情接口清单",
        notes=[
            "页面入口来自 src/router 中的 /projDetail 路由，实际页面为 src/views/projPart/projDetail/index.vue。",
            "一级模块归到投前管理；二级模块使用页面 Title/value-title。",
            "仅统计标题模块下实际启用、且位于 src/views 下的组件文件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入。",
        ],
        entry_files=[normalize_rel(router_file, project_root), normalize_rel(entry_path, project_root)],
        modules=modules,
        primary_module_name=scenario_primary_module_name("proj-detail"),
    )


def analyze_business_detail(project_root: Path) -> ScenarioResult:
    router_file, entry_path, route_title = find_route_page_by_path(project_root, "/businessDetail")
    raw_modules = parse_title_modules(entry_path, project_root, allowed_prefixes=("src/views",))
    if not raw_modules:
        raise ValueError("未能从 businessDetail 页面识别到 Title/value-title 模块。")

    api_cache: dict[str, dict[str, EndpointRecord]] = {}
    modules = [merge_module_interfaces(module_name, component_paths, project_root, api_cache) for module_name, component_paths in raw_modules]

    display_title = route_title or "businessDetail"
    return ScenarioResult(
        scenario="business-detail",
        title=f"{display_title}详情接口清单",
        notes=[
            "页面入口来自 src/router 中的 /businessDetail 路由，实际页面为 src/views/businessView/index.vue。",
            "一级模块归到投后管理；二级模块使用页面 Title/value-title。",
            "仅统计标题模块下实际启用、且位于 src/views 下的组件文件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入。",
        ],
        entry_files=[normalize_rel(router_file, project_root), normalize_rel(entry_path, project_root)],
        modules=modules,
        primary_module_name=scenario_primary_module_name("business-detail"),
    )


def build_markdown(result: ScenarioResult) -> str:
    lines: list[str] = [f"# {build_markdown_primary_heading(result)}", ""]

    if result.notes:
        lines.append("## 说明")
        for note in result.notes:
            lines.append(f"- {note}")
        lines.append("")

    if result.entry_files:
        lines.append("## 入口文件")
        for entry_file in result.entry_files:
            lines.append(f"- `{entry_file}`")
        lines.append("")

    lines.append("## 模块接口")
    lines.append("")

    for module in result.modules:
        lines.append(f"### {module.module_name}")
        if module.component_files:
            lines.append(f"- 组件文件：{', '.join(f'`{path}`' for path in module.component_files)}")
        if module.interfaces:
            for item in module.interfaces:
                component_text = "、".join(f"`{path}`" for path in item.component_files)
                interface_name = item.interface_name or "未匹配到 ApiOperation"
                display_url = display_api_url(item.url)
                line = (
                    f"- `{item.method} {display_url}` | 接口名：`{interface_name}` | 函数：`{item.function_name}` "
                    f"| API文件：`{item.api_file}:{item.api_line}` | 来源组件：{component_text}"
                )
                lines.append(line)
        else:
            lines.append("- 未在对应组件文件中识别到直接 import 的 `src/api` 接口。")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_tool_input(result: ScenarioResult) -> str:
    lines: list[str] = []
    seen: set[tuple[str, str, tuple[str, str]]] = set()
    primary_module = result_primary_module_name(result)
    for module in result.modules:
        for item in module.interfaces:
            key = (primary_module, module.module_name, interface_match_key(item))
            if key in seen:
                continue
            seen.add(key)
            operation_name = item.interface_name or item.function_name
            lines.append(f"{item.method} {display_api_url(item.url)} {primary_module} {module.module_name} {operation_name}")
    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def write_result_files(output_dir: Path, result: ScenarioResult) -> None:
    prefix = result.scenario
    json_path = output_dir / f"{prefix}_api_map.json"
    md_path = output_dir / f"{prefix}_api_map.md"
    tool_input_path = output_dir / f"{prefix}_api_doc_tool_input.txt"
    module_payloads = []
    for module in result.modules:
        module_payload = asdict(module)
        for item in module_payload.get("interfaces", []):
            item["url"] = display_api_url(item.get("url", ""))
        module_payloads.append(module_payload)

    json_payload = {
        "scenario": result.scenario,
        "title": result.title,
        "primary_module_name": result_primary_module_name(result),
        "notes": result.notes,
        "entry_files": result.entry_files,
        "modules": module_payloads,
    }

    json_path.write_text(json.dumps(json_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(build_markdown(result), encoding="utf-8")
    tool_input_path.write_text(build_tool_input(result), encoding="utf-8")


def append_combined_outputs(output_dir: Path, results: list[ScenarioResult]) -> None:
    combined_md_path = output_dir / "all_api_map.md"
    combined_tool_path = output_dir / "all_api_doc_tool_input.txt"

    default_header = "# 基金接口总清单\n\n> 说明：本文件由 api_code_auto skill 脚本追加生成。若需要再走 api_doc_tool，可使用同目录下的 all_api_doc_tool_input.txt。"
    if combined_md_path.is_file():
        combined_md = read_text(combined_md_path).rstrip() + "\n"
    else:
        combined_md = default_header + "\n"

    header = default_header
    block_pattern = re.compile(r"(?ms)^# [^\n]*\n.*?(?=^# [^\n]*$|\Z)")
    for index, match in enumerate(block_pattern.finditer(combined_md)):
        block = match.group(0).strip()
        heading = block.splitlines()[0].strip()
        if index == 0 and heading == "# 基金接口总清单":
            header = block
            continue

    generated_blocks: OrderedDict[str, str] = OrderedDict()
    for result in results:
        block = build_markdown(result).strip()
        generated_blocks[block.splitlines()[0].strip()] = block

    # 汇总表每次都按 skill 的场景方法顺序重排已生成块；不再保留旧块所在位置。
    combined_blocks = [header, *generated_blocks.values()]
    combined_md_path.write_text("\n\n".join(block.strip() for block in combined_blocks).rstrip() + "\n", encoding="utf-8")

    generated_lines: list[str] = []
    seen_tool_lines: set[tuple[str, str, tuple[str, str]]] = set()
    for result in results:
        primary_module = result_primary_module_name(result)
        for module in result.modules:
            for item in module.interfaces:
                key = (primary_module, module.module_name, interface_match_key(item))
                if key in seen_tool_lines:
                    continue
                seen_tool_lines.add(key)
                operation_name = item.interface_name or item.function_name
                generated_lines.append(f"{item.method} {display_api_url(item.url)} {primary_module} {module.module_name} {operation_name}")

    payload = "\n".join(generated_lines).rstrip()
    combined_tool_path.write_text(payload + ("\n" if payload else ""), encoding="utf-8")


def scenario_builders() -> dict[str, object]:
    return {
        "login": analyze_login,
        "add-fund": analyze_add_fund,
        "fund-detail": analyze_fund_detail,
        "tzzjj-detail": analyze_tzzjj_detail,
        "pre-project": analyze_pre_project,
        "project-manage": analyze_project_manage,
        "proj-detail": analyze_proj_detail,
        "business-detail": analyze_business_detail,
    }


def collect_page_results(project_root: Path, keys: Iterable[str] = BASE_SCENARIO_KEYS) -> list[ScenarioResult]:
    builders = scenario_builders()
    return [normalize_result_module_names(builders[key](project_root)) for key in keys]


def collect_results(project_root: Path, scenario: str) -> list[ScenarioResult]:
    builders = scenario_builders()

    if scenario == "project-pages":
        keys = ("pre-project", "project-manage", "proj-detail", "business-detail")
        return collect_page_results(project_root, keys)
    if scenario == "frontend-url-match":
        page_results = collect_page_results(project_root)
        return [normalize_result_module_names(analyze_frontend_url_match(project_root, page_results))]
    elif scenario == "all":
        page_results = collect_page_results(project_root)
        results = page_results + [analyze_frontend_url_match(project_root, page_results, append_to_page_results=True)]
        return [normalize_result_module_names(result) for result in results]
    else:
        keys = (scenario,)

    return [normalize_result_module_names(builders[key](project_root)) for key in keys]


def main() -> None:
    args = parse_args()
    project_root = Path(args.project_root).resolve()
    output_dir = Path(args.output_dir).resolve()

    if not project_root.is_dir():
        raise FileNotFoundError(f"项目根目录不存在: {project_root}")

    ensure_dir(output_dir)

    results = collect_results(project_root, args.scenario)
    summary_lines: list[str] = []
    for result in results:
        write_result_files(output_dir, result)
        summary_lines.append(f"[{result.scenario}] modules: {len(result.modules)}")

    if args.append_combined:
        append_combined_outputs(output_dir, results)
        summary_lines.append("[combined] updated all_api_map.md and all_api_doc_tool_input.txt")

    print("\n".join(summary_lines))


if __name__ == "__main__":
    main()
