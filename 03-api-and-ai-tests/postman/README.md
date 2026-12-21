# Snipe-IT Postman / Newman 接口回归集合

## 文件说明
- `snipeit-qa-collection.json`：Snipe-IT 核心鉴权与绕过前端拦截回归集合（Collection v2.1，共 5 个幂等/拦截型请求、10 条断言）。
- `snipeit-local.env.template.json`：本地环境脱敏模板（`admin_token` 默认留空，严禁向仓库提交明文 Token）。

## 覆盖接口与断言要点
1. `GET 资产列表 (200)`：验证管理员 Bearer Token 正常鉴权及 `total` / `rows` 返回结构。
2. `GET 未授权访问 (401)`：验证携 `Accept: application/json` 且无 Token 时返回 `401` 与 JSON 错误提示（无 `302` 登录页重定向）。
3. `靶点1-强删在借员工 (拦截)`：`DELETE /api/v1/users/{{staff_user_id}}`，验证 HTTP `200` 假象下业务层返回 `status: "error"` 及 `messages.assigned_assets` 提示。
4. `靶点4-强删被引用型号 (拦截)`：`DELETE /api/v1/models/{{in_use_model_id}}`，验证无物理外键下业务层拦截删除。
5. `靶点2-强借Pending资产 (拦截)`：`POST /api/v1/hardware/{{pending_asset_id}}/checkout`，验证不可部署状态拦截借出。

## Newman CLI 运行命令（PowerShell）
在仓库根目录 `QA-Portfolio-4Weeks/` 下执行，通过 `--env-var` 运行时动态注入管理员 Token：

```powershell
newman run 03-api-and-ai-tests/postman/snipeit-qa-collection.json `
  -e 03-api-and-ai-tests/postman/snipeit-local.env.template.json `
  --env-var "admin_token=<你的管理员Token>"
```

## 实测基准结果（Day 7，2026-12-21）
- `iterations: 1` | `requests: 5 (0 failed)` | `assertions: 10 (0 failed)` | `total run duration: 670ms` | `average response time: 54ms` | `EXIT_CODE=0`。
