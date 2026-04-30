---
name: api-doc-organizer-sjh
description: 从 OpenAPI JSON、Postman Collection、单条 Postman 请求对象、Java Controller、METHOD+PATH 文本、原始 URL、接口截图 OCR 文本中提取业务接口；过滤系统类、调试类、公共下拉类和静态资源；按模块输出标准 Markdown。用于整理接口文档，或维护当前目录的 `api_doc_tool` 在线工具。
---

# 接口文档一键整理器_SJH

使用这个 skill 时，优先围绕当前目录中的现有工具工作：

- `./index.html`：页面结构与输入区
- `./styles.css`：页面样式
- `./app.js`：来源识别、接口解析、过滤、命名、分组、Markdown 导出
- `./server.js`：本地与局域网 HTTP 服务
- `./start_tool.cmd`：局域网访问启动脚本
- `./start_local_domain.cmd`：本地域名访问启动脚本
- `./setup_local_domain.ps1`：Windows hosts 映射脚本

需要查看命名、过滤和输出约束时，读取 [references/conversion-contract.md](references/conversion-contract.md)。

## 快速流程

1. 先判断用户是要“直接整理接口文档”，还是要“修改这个在线工具”。
2. 如果只是做一次接口整理，优先复用 `./app.js` 里的现有解析、过滤与命名规则。
3. 如果输入格式暂不支持，优先补来源识别和解析逻辑，不要只手工修当前这一批结果。
4. 输出保持为按一级模块、二级功能分组的标准 Markdown。
5. 除非用户明确要求改版，否则保持当前工具的产品形态不变。

## 输入来源

优先支持以下输入：

- OpenAPI `JSON`
- Postman Collection `JSON`
- 单条 Postman 请求对象
- Java `Controller` 源码
- `METHOD /path` 或纯 URL 文本
- OCR 后的接口截图文本

## 维护口径

- 解析、分组、过滤、命名逻辑改 `./app.js`
- 页面结构改 `./index.html`
- 样式改 `./styles.css`
- 本地服务和启动方式改 `./server.js` 与启动脚本

## all_api_map.md 接口名规则

- 处理 `all_api_map.md` 时，生成的新接口名仍保持 `【方法】-【模块】-【功能】-操作` 格式。
- “操作”优先取 md 文件里已有的接口名，不要先按 URL 关键字重新推断。
- 取值顺序：行内 `接口名/接口名称/API名称/操作` 字段 -> 标准标题 `【METHOD】-【模块】-【功能】-操作` 的操作部分 -> 路径后括号里的接口名。
- 如果 md 行里没有明确接口名，就继续走原来的路径、函数名、描述推断逻辑，不要硬补。
- 解析行内接口名时，只做轻量空白和反引号清洗，不要把整行传给 payload/JSON 类过滤逻辑；`/xxx?id=${id}` 这类占位符容易被误判，导致 `接口名：xxx` 丢失。
- 相关方法在 `./app.js`：`buildAllApiMapOperationName`、`extractAllApiMapInlineApiName`、`extractOperationFromMarkdownApiName`。

## 校验

- 修改 `app.js` 后先运行 `node --check ./app.js`
- 修改 `server.js` 后先运行 `node --check ./server.js`
- 如果改了识别规则，优先用工具现有页面回归验证，而不是只看代码
