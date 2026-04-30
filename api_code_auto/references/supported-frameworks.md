# Supported Frameworks

## 当前覆盖

- Spring MVC / Spring Boot
  - `@RequestMapping`
  - `@GetMapping`
  - `@PostMapping`
  - `@PutMapping`
  - `@DeleteMapping`
  - `@PatchMapping`
- NestJS
  - `@Controller`
  - `@Get`
  - `@Post`
  - `@Put`
  - `@Delete`
  - `@Patch`
  - `@Options`
  - `@Head`
- Express
  - `app.get(...)`
  - `app.post(...)`
  - `router.get(...)`
  - `router.post(...)`
  - `router.route('/x').get(...).post(...)`
  - 同文件内 `app.use('/prefix', router)` 与 `router.use('/prefix', childRouter)` 前缀拼接
- FastAPI
  - `@app.get(...)`
  - `@router.post(...)`
  - `@router.api_route(..., methods=[...])`
  - `APIRouter(prefix='/v1')`
- Flask
  - `@app.route(...)`
  - `@bp.route(...)`
  - `Blueprint(..., url_prefix='/v1')`
- ASP.NET Core
  - `[Route("...")]`
  - `[HttpGet]`
  - `[HttpPost]`
  - `[HttpPut]`
  - `[HttpDelete]`
  - `[HttpPatch]`
  - `[AcceptVerbs(...)]`

## 已知限制

- 常量拼接路径、配置化前缀、代码生成路由，通常无法完全展开。
- Express 只对“同文件内可见的挂载关系”做自动前缀推导，跨文件导入链复杂时可能丢前缀。
- 自定义注解、自定义装饰器、自定义路由封装器默认不会自动识别。
- 只提取显式声明的接口定义，不推断 Swagger 注释、前端请求代码或抓包结果。

## 建议复核点

- 项目主入口中的统一前缀，例如 `app.use('/api', ...)`
- 网关层或 BFF 层二次转发路由
- 使用注解别名、继承基类 Controller、组合装饰器的项目
- 使用 `include_router`、插件注册或动态 import 的项目
