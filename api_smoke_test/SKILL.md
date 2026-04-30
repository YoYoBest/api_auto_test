---
name: api-smoke-test
description: 根据接口 Markdown 文档自动生成 pytest 接口冒烟测试脚本，并按文档目录标题生成上下级目录关系。适用于 `Hzzb_api_docs.md`、`all_api_map.md` 这类包含 `# / ## / ###` 标题、`路径/描述/标签` 字段的接口文档。
---

# API Smoke Test

使用这个 skill 处理下面这类任务：

- “根据接口文档生成冒烟测试脚本”
- “按接口文档目录生成测试目录”
- “把 Markdown 接口清单转成 pytest 接口可达性检查”
- “把 Postman Collection 转成 pytest 冒烟用例”
- “运行所有冒烟用例并生成 Allure 报告”
- “把 login/rsa 老框架用例迁移到当前 smoke_tests 中运行”

默认工具路径：

- 生成器：`D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\scripts\generate_api_smoke_tests.py`
- HZZB 文档：`D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\Hzzb_api_docs.md`
- 推荐输出：`D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests`
- 默认系统 URL：`http://111.0.103.101:5443/`
- UIM 登录 URL：`http://111.0.103.101:5443/ezgo/ezgo-uim`
- Allure 最新路径记录：`D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\latest_allure_paths.txt`

## 快速命令

```powershell
python D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\scripts\generate_api_smoke_tests.py `
  --doc D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\Hzzb_api_docs.md `
  --output-dir D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests `
  --clean
```

如果当前环境没有 `python` 命令，先调用 Codex 的 `load_workspace_dependencies`，再使用返回的 bundled Python 路径执行同一条命令。

## Python 依赖

当前测试框架使用：

- `pytest`
- `requests`
- `allure-pytest`
- `pycryptodome`
- `python-dotenv`

如果缺依赖，用 bundled Python 安装：

```powershell
& "C:\Users\caixi\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -m pip install pytest requests allure-pytest pycryptodome python-dotenv
```

## 文档解析规则

生成器按 Markdown 标题自动还原上下级目录关系：

- `#`：系统或最大业务域，例如 `基金管理`。
- `##`：模块目录，例如 `新增基金`、`基本信息`。
- `###` 且标题包含 `【GET】/【POST】/【DELETE】/...`：接口条目。
- 接口条目下方读取：
  - `路径：` 作为请求 URL。
  - `描述：` 中的 `函数`、`API文件`、`来源组件` 作为测试注释和 manifest 元数据。
  - `标签：` 作为辅助归属信息。
  - `来源：` 记录接口文档来源。

生成目录时使用标题层级，不靠接口标题里的模块名猜测归属；这样文档目录怎么排，测试目录就怎么排。

## 输出内容

生成目录中会包含：

- `smoke_client.py`：公共请求客户端，所有测试共用。
- `manifest.json`：完整接口清单和目录树，便于人工检查上下级关系。
- `README.md`：运行说明。
- 多个 `test_*.py`：每个接口一个 pytest 冒烟用例。

## 冒烟检查口径

- 默认只断言接口未返回 `5xx`，业务参数缺失导致的 `4xx` 视为服务已响应。
- 默认被测服务地址为 `http://111.0.103.101:5443/`；如需临时切换环境，再用 `SMOKE_BASE_URL` 覆盖。
- `SMOKE_TOKEN` 可选，自动写入 `Authorization: Bearer ...`。
- `SMOKE_COOKIE` 可选，适合复用浏览器登录态。
- 路径里的 `${id}`、`${fundId}` 等变量会优先读取 `SMOKE_VAR_id`、`SMOKE_VAR_fundId`；未配置时用 `1` 兜底。
- 新增、修改、删除、保存、提交、审批等可能改数据的接口默认跳过；确需执行时设置 `SMOKE_ALLOW_MUTATION=1`。

## 运行测试

`smoke_tests` 根目录必须保留 `pytest.ini`：

```ini
[pytest]
addopts = -p no:cacheprovider
```

这个配置用于禁用 pytest 缓存，避免在 `D:\Auto_Testing\ai_skill_lib` 根目录生成 `pytest-cache-files-*` 临时目录。

```powershell
$env:SMOKE_BASE_URL="http://111.0.103.101:5443/"
$env:SMOKE_TOKEN="你的 token，可选"
pytest D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests
```

执行全量含改数据接口：

```powershell
$env:SMOKE_ALLOW_MUTATION="1"
pytest D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests
```

## 生成 Allure 报告

## Allure 模块顺序

Allure 报告只需要保证“模块名/目录名”的排列顺序跟 `Hzzb_api_docs.md` 中出现的模块顺序一致，不要求所有接口按全局接口顺序逐条排序。

口径：

- 模块顺序来源于 `Hzzb_api_docs.md` 的标题结构，按 `#`、`##` 标题首次出现顺序取模块路径。
- 示例：`基金管理 / 新增基金`、`基金管理 / 基本信息`、`基金管理 / 账户信息` 这种模块路径按文档中的出现顺序展示。
- 模块内部的接口用例不做全局强制排序；保留 pytest/文件名的自然顺序即可。
- 不要使用 `pytest_collection_modifyitems()` 把全部接口按 `test_0001` 到 `test_0423` 做全局重排。
- 如果后续需要控制 Allure 的模块展示顺序，优先在生成目录或报告元数据层面处理模块顺序，而不是改变每条接口的执行顺序。
- 登录、RSA、Postman 补充用例不属于 `Hzzb_api_docs.md` 模块顺序，默认排在文档模块之后或保持独立目录展示。

验证口径：

- 检查 Allure 左侧 Suites/Packages 中一级、二级模块的顺序是否符合 `Hzzb_api_docs.md`。
- 不要求同一个模块下每条接口都跨模块连续编号展示。

运行所有用例并生成新报告时，用时间戳目录，避免覆盖旧结果：

```powershell
$stamp=Get-Date -Format 'yyyyMMdd_HHmmss'
$root='D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb'
$tests=Join-Path $root 'smoke_tests'
$results=Join-Path $root "allure-results-full-$stamp"
$report=Join-Path $root "allure-report-full-$stamp"
New-Item -ItemType Directory -Force -Path $results | Out-Null
$env:SMOKE_TIMEOUT='10'
$env:SMOKE_ALLOW_MUTATION='1'
& "C:\Users\caixi\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -m pytest $tests --alluredir $results -q --tb=short
$pytestExit=$LASTEXITCODE
Set-Content -Path (Join-Path $root 'latest_allure_paths.txt') -Value @("RESULTS=$results","REPORT=$report","PYTEST_EXIT=$pytestExit") -Encoding UTF8
allure generate $results -o $report --clean
```

打开最新报告：

```powershell
$paths=Get-Content -Path 'D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\latest_allure_paths.txt' -Encoding UTF8
$report=($paths | Where-Object { $_ -like 'REPORT=*' }) -replace '^REPORT=',''
Start-Process -WindowStyle Hidden -FilePath 'allure' -ArgumentList @('open',$report)
```

注意：`allure open` 会启动本地服务并占用进程，推荐用 `Start-Process` 后台打开。

## login/rsa 老框架用例迁移

当用户要求把旧框架中的 `login/rsa` 用例放到当前 `smoke_tests` 中运行时，来源路径为：

`D:\Auto_Testing\API_Tesing\Postman\杭州资本\api_test_framework`

需要同步到：

`D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests`

必须包含：

- `src/`：原框架客户端、配置、RSA 加密逻辑。
- `conftest.py`：提供 `settings`、`uim`、`api` fixture。
- `.env`：登录配置。

`conftest.py` 必须保证路径无关，文件开头需要把 `smoke_tests` 根目录加入 `sys.path`：

```python
import sys
from pathlib import Path

SMOKE_TESTS_ROOT = Path(__file__).resolve().parent
if str(SMOKE_TESTS_ROOT) not in sys.path:
    sys.path.insert(0, str(SMOKE_TESTS_ROOT))
```

当前 `.env` 登录配置口径：

```text
EZGO_BASE_URL=http://111.0.103.101:5443/ezgo/ezgo-uim
EZGO_USERNAME=caitengteng
EZGO_PASSWORD=888888
EZGO_TENANT_ID=1001
EZGO_RSA_SCHEME=pkcs1_v1_5
```

`/doLogin` 的 `password/requestId` 是一次性加密值，不要直接复用 Postman Collection 中导出的旧请求体；登录用例应复用 `uim.do_login()`，由运行时先调 `/rsa` 再加密密码登录。

## Postman Collection 生成

当用户提供 Postman Collection，例如：

`C:\Users\caixi\Desktop\杭州资本.postman_collection.json`

处理规则：

- 先用 Python `json` 解析；如果 collection 末尾缺括号导致不是严格 JSON，允许在内存中兼容修复，不要修改用户桌面原文件。
- 递归遍历 `item`，只有包含 `request` 的节点生成用例。
- 输出必须放到用户指定的 `smoke_tests` 下；如果用户要求“重新生成一个新的”，不要覆盖已有目录。
- 当前杭州资本 Collection 识别到的公共登录接口为：
  - `POST http://111.0.103.101:5443/ezgo/ezgo-uim/rsa`
  - `POST http://111.0.103.101:5443/ezgo/ezgo-uim/doLogin`
- 生成到根目录 `D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests\登录` 时，测试文件命名为 `test_postman_login.py`。

生成的登录用例应使用当前 fixture：

- `test_postman_rsa_success(uim)`
- `test_postman_do_login_success(uim, settings)`

生成后至少验证：

```powershell
& "C:\Users\caixi\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -m pytest D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests\登录 -q --tb=short
```

## 示例用例处理

- `login/test_do_login.py` 中“错误密码登录”负向用例当前已注释保留，不删除。
- `login/test_login_and_info_examples.py` 中 `test_get_info_example` 是 Postman 未提供真实获取信息接口时的占位示例；如果没有 `EZGO_INFO_PATH`，会产生 skipped。没有真实接口时应注释保留，不要让报告出现无意义 skipped。
- 如果用户后续提供真实信息接口，再恢复该示例并在 `.env` 中配置 `EZGO_INFO_PATH=/真实路径`。

## 清理目录

可以删除：

- 任意 `__pycache__`
- `D:\Auto_Testing\ai_skill_lib` 根目录下的 `pytest-cache-files-*`
- 空的旧中间目录，例如已搬空的 `postman_collection`
- 已迁移完成后只剩 README/空壳的临时生成目录

不要删除：

- `src`
- `.env`
- `conftest.py`
- `smoke_client.py`
- `manifest.json`
- `基金管理`
- `资源池`
- `项目管理`
- `登录`
- `pytest.ini`

删除前必须先确认目标路径在：

`D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests`

如果删除的是根目录下的 `pytest-cache-files-*`，必须确认路径严格匹配：

`D:\Auto_Testing\ai_skill_lib\pytest-cache-files-*`

避免误删其他目录。

## 修改生成逻辑的位置

- 解析 Markdown：`parse_api_doc()`
- 构建目录树：`build_tree()`
- 写公共客户端：`write_common_client()`
- 写单接口测试文件：`test_file_content()`
- 落盘测试和 manifest：`write_tests()`

每个方法都保留了中文注释，后续如果文档格式变化，优先扩展这些方法，不要手工批量改生成后的测试文件。
