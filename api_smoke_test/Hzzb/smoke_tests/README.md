# 接口冒烟测试

本目录由 `generate_api_smoke_tests.py` 自动生成，共 423 个接口。

## 运行

```powershell
$env:SMOKE_BASE_URL="http://111.0.103.101:5443/"
$env:SMOKE_TOKEN="你的 token，可选"
pytest "D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests"
```

公共客户端已内置默认被测服务地址 `http://111.0.103.101:5443/`，临时切换环境时再设置 `SMOKE_BASE_URL`。

默认跳过新增、修改、删除等可能改数据的接口。如需完整执行：

```powershell
$env:SMOKE_ALLOW_MUTATION="1"
pytest "D:\Auto_Testing\ai_skill_lib\API\api_smoke_test\Hzzb\smoke_tests"
```

路径中的 `${id}`、`${fundId}` 等占位符会优先读取 `SMOKE_VAR_id`、`SMOKE_VAR_fundId`，未配置时使用 `1`。
