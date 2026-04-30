# 转换约定

`api_doc_tool` 的目标是把不同来源的接口清单统一整理成标准 Markdown。

## 支持来源

- OpenAPI `JSON`
- Postman Collection `JSON`
- 单条 Postman 请求对象
- Java `Controller` 源码
- `METHOD /path` 文本
- 纯 URL 文本
- OCR 提取后的接口文本

## 输出结构

输出按下面结构组织：

```md
# 一级模块
## 二级功能
- 【请求方法】【一级模块】【二级功能】操作
```

## 过滤原则

默认过滤以下内容：

- `health`、`ping`、`test`、`mock`、`debug`
- `actuator`、`swagger`、`api-docs`
- 明显属于静态资源或伪接口的地址
- 公共下拉、公共字典、页面初始化类支撑接口

## 维护要求

- 优先复用 `app.js` 现有逻辑
- 新增输入格式时，先补来源识别，再补解析逻辑
- 不要只为单次结果手工硬编码
