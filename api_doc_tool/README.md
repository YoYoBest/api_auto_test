# 接口文档一键整理器_SJH

一个零依赖的前端小工具，用于把接口清单自动整理成标准 Markdown 结构。

## 当前能力

- 自动识别有用接口，过滤 `health`、`ping`、`test`、`mock`、`actuator`、`internal`、`debug` 等无效接口
- 自动命名为 `【请求方法】-【一级模块】-【二级功能】-操作`
- 按一级模块、二级功能自动归类
- Markdown 源文件按原文顺序输出，不再按模块名或接口名重排
- 相同接口只在同一模块上下文内去重；跨模块复用的接口会分别保留
- 支持本地文件上传、目录选择、内容粘贴
- 输出可复制、可下载的 Markdown

## 当前支持

- OpenAPI `JSON`
- Postman Collection `JSON`
- Java `Controller` 源码
- `GET /path 描述`
- 纯 URL 接口行
- 单条 Postman 请求对象

## 输入上限

- 单文件最多识别 `100000` 字
- 单次粘贴内容最多识别 `100000` 字
- 单张 OCR 图片识别文本最多识别 `100000` 字
- 超出部分会自动截断，并在页面提示 warning

## 使用方式

1. 打开 `api_doc_tool/index.html`
2. 选择接口文件、接口源码目录，或粘贴原始内容
3. 点击“一键转换”
4. 在右侧查看整理结果和 Markdown 预览
5. 点击“复制 Markdown”或“下载 .md”

## 局域网访问

如果你希望像 `http://172.29.237.150:5445` 这样访问：

1. 进入 `api_doc_tool`
2. 运行 `node server.js`
3. 浏览器打开控制台输出的地址

也可以直接双击 `api_doc_tool/start_tool.cmd`

说明：

- 默认监听 `0.0.0.0:5445`
- 同一局域网其他电脑可以通过 `http://你的IP:5445` 访问
- 已关闭静态资源缓存，刷新后会优先加载最新脚本

## 本地域名访问

如果你希望像 `http://api-sjh.local:5445` 这样访问：

1. 以管理员身份运行 `api_doc_tool/setup_local_domain.ps1`
2. 双击 `api_doc_tool/start_local_domain.cmd`
3. 浏览器打开 `http://api-sjh.local:5445`

说明：

- 默认把 `api-sjh.local` 映射到 `127.0.0.1`
- 如果你想换名字，可以修改 `DOMAIN_NAME`
- 这个域名默认只在当前电脑生效
- 其他电脑如果也想用这个域名，需要各自增加 `hosts` 映射

## 已知限制

- 目前未内置 OpenAPI `YAML` 解析
- Java Controller 解析走规则匹配，复杂注解写法需要后续增强
- 中文模块命名优先依赖 `tag`、`summary`、`controller`、`path` 信息质量

## 下一步建议

- 增加 OpenAPI YAML 解析
- 增加自定义命名规则配置
- 增加 AI 兜底归类与重命名
- 增加结果手工修正和规则记忆
