# [资产 CSV 导入接口] 存在业务校验失败行时，处理接口直接返回 HTTP 500

## 1. 基本信息
- **缺陷编号**：BUG-002（对应测试排查编号：`CSV-02`）
- **所属模块**：资产管理 - CSV 导入 API（`POST /api/v1/imports/process/{id}`）
- **归属初步判定**：后端控制器（`ImportController::process` 对业务校验失败硬编码返回 HTTP `500`）
- **测试环境**：本地 Docker 部署 Snipe-IT `v8.8.6`（`http://localhost:8000`）+ MariaDB `11.8.10`（宿主机映射 `127.0.0.1:13306`）；浏览器：Chrome（F12 Network）
- **复现概率**：必现（只要导入 CSV 中包含任意校验失败行即触发）
- **严重程度 / 优先级**：Medium / P2（不阻断导入与错误展示功能，但混淆 `4xx` 与 `5xx` 语义，线上易触发误报警、污染服务端错误率，并可能诱导调用方或自动化脚本做无效重试）
- **缺陷类型**：接口规范 / HTTP 状态码异常

## 2. 影响摘要
批量导入 CSV 时，重复资产编号、缺必填型号、负数金额都属于**客户端数据校验失败**，服务端并没有崩溃——4 行脏数据被正常拦截、其余 3 行照样写进了数据库。但 `POST /api/v1/imports/process/1` 直接硬编码返回了 `500 Internal Server Error`。

这个问题虽然不阻断功能，但混淆了 `4xx` 和 `5xx` 的语义：放到线上环境，通常会触发误报警、污染服务端错误率指标，也可能让上游调用方或脚本误以为服务异常而去做无效重试，同时也容易把排查方向带偏。

## 3. 前置条件与测试数据
- **前置条件**：管理员已登录，Snipe-IT 与 MariaDB 容器运行正常。
- **测试文件**：`02-test-cases/csv-samples/malformed-assets-utf8.csv`（7 行测试数据，包含重复 `asset_tag`、缺必填 `model_id`、负数金额 `-100`、超 255 字符名称等校验失败行）。

## 4. 复现步骤
1. 打开 Chrome F12 切到 `Network` 面板（勾选保留日志，筛选 Fetch/XHR）。
2. 进入 Snipe-IT 资产 CSV 导入页面，上传 `malformed-assets-utf8.csv`。
3. 导入类型选「资产」，不勾选「更新现有数值?」，点击提交导入。
4. 在 F12 `Network` 中查看 `POST /api/v1/imports/process/1` 的响应状态码与响应体。

## 5. 预期结果 vs 实际结果
- **预期结果**：
  - 属于客户端上传数据校验不通过，接口应返回 `422 Unprocessable Entity` 或 `400 Bad Request`（或者若项目统一走业务包装结构，也可以像靶点 1/2/4 那样返回 `200` + `status: "import-errors"` 明细），不应返回表示服务端内部故障的 `5xx`。
- **实际结果**：
  - `POST /api/v1/imports/process/1` 返回 **HTTP `500 Internal Server Error`**，响应体中包含结构化的 `import-errors` 校验明细（前端靠它渲染了 `#errors-table`），且 3 条合法/未拦截数据实际已入库（`id=11～13`），服务端并未发生崩溃。

## 6. 排错证据链
- **F12 Network 抓包实测**：请求 `POST http://localhost:8000/api/v1/imports/process/1`，HTTP 状态码明确为 **`500`**，但响应体返回的是正常 JSON 格式的 `import-errors` 错误清单，而不是 Laravel 崩溃页。
- **数据库查库对照**：`assets` 表确认本批 3 行已正常写入（`id=11` `ASSET-CSV-OK01`、`id=12` `ASSET-CSV-TEXTCOST`、`id=13` `ASSET-CSV-INJECT`），4 行被正常拦截未写入，说明导入逻辑是受控结束的，不是中途炸掉。
- **后端白盒源码核验**：定位到 `app/Http/Controllers/Api/ImportController.php` L423～425，确认是代码里直接把 `500` 写死了：

```php
// app/Http/Controllers/Api/ImportController.php L423-425
if ($errors) { // Failure
    return response()->json(Helper::formatStandardApiResponse('import-errors', $tallyPayload, $errors), 500);
}
```

## 7. 根因总结、同文件横向排查与修复建议
- **根因**：控制器在 `$errors` 非空时直接硬编码传了状态码 `500`，把“业务数据校验不通过”和“服务端内部异常”混为一谈。
- **同文件（`ImportController.php`）其余 `500` 横向排查**：
  顺手检索了同文件里另外两处返回 `500` 的分支，做客观区分（不“一刀切”全当 Bug 报）：

| 行号 | 触发分支 | 当前状态码 | 合理性判断与建议 |
| :--- | :--- | :---: | :--- |
| **L256** | `Storage::putFileAs(...)` 磁盘/存储写入失败 | `500` | **合理**：属于真实服务端存储/I/O 异常，保持 `500` |
| **L307** | `$import` 记录不存在，或非上传者/非超管越权调用（代码刻意合并为“not found”分支防止枚举泄露他人文件存在性） | `500` | **不合理**：更适合改为 **`404`**（既纠正 `5xx` 语义，又保留原本防探测存在性的安全意图） |
| **L424** | 存在任意 CSV 业务校验失败行（`$errors` 非空） | `500` | **不合理**：建议改为 **`422`** 或 **`400`** |

- **修复建议与回归提醒**：
  1. 将 L424 业务校验失败状态码改为 `422 Unprocessable Entity`（或 `400 Bad Request`），L307 同步评估改为 `404`；
  2. **改动前风险核查**：修改 L424 状态码前，需要先核对前端导入向导是否依赖 `500`（或特定错误回调分支）来触发 `#errors-table` 报错表渲染，确保前后端联调兼容，避免改动后影响报错正常展示。

## 8. 社区查重说明
- 检索 `grokability/snipe-it` GitHub Issues，大部分 `/api/v1/imports/process` 报 `500` 的反馈集中在 PHP 内存超限、超时或数据库约束异常（如 `#4492` 等），而这里是在容器资源正常、逻辑可控的情况下由控制器主动硬编码返回 `500`，属于明确的接口状态码设计缺陷。
