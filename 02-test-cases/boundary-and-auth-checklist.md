# 边界值与权限越界核查清单

> **更新进度**：Phase 1（Day 3～Day 5）已完成 Web 端边界、软删除恢复、XSS、垂直/水平越权与并发实测；**Phase 2 Day 6（12/20～12/21）**已完成 Postman Bearer Token 鉴权（`401`）、普通员工 API 垂直越权（`403`）及 **5 大绕过前端置灰核心 API 靶点实测与查库核验**。

## 1. 关键字段边界值清单（已实测）
| 模块 | 字段名 | 业务约束 / 数据库字段类型 | 最小边界实测 | 最大边界实测 | 特殊字符 / 空格 / 异常输入结论 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 资产管理 | `asset_tag`（资产编号） | 必填、唯一约束 | — | — | 1. 重复编号 `ASSET-001` 及带前后空格 `' ASSET-001 '` 均被后端 `trim()` 后拦截；2. **软删除复用与恢复冲突实测（Day 4）**：软删 `ASSET-TEST-002`（`id=5`）后可新建同名资产（`id=7`）；再尝试从回收站 `Restore` 旧记录 `id=5` 时，F12 返回 `302` 跳转并红字拦截 `Error restoring Asset: The asset tag must be unique.`，DB `id=5` 仍保持软删、`id=7` 为活跃，未触发 `500` 或双活重名 |
| 资产管理 | `purchase_cost`（采购价） | 数值金额 / `DECIMAL(20,2)` | `-100` 拦截（提示仅允许数字、小数点、逗号） | `99999999999999`（14 位）可落库为 `.00`（兼容多币种大面额，By Design）；20 个 `9` 触发后端友好拦截（`302` 提示不可超 `999999999999999999.99`，无 500） | **超两位小数实测（Day 4）**：输入 `12.345` 直接保存成功，页面与 DB `assets.purchase_cost` 均一致四舍五入为 `12.35`（若业务严禁超两位小数可作为轻微提示缺失建议） |
| 资产管理 | `purchase_date`（采购日期） | 日期字段 | — | — | **未来日期实测（Day 4）**：填入 `2029-01-01` 未被拦截直接静默落库；需结合预购场景评估，属业务校验宽松/风险关注点 |
| 资产管理 | `notes`（备注） | 文本字段 | — | — | 输入 `<script>alert('xss')</script>` 保存后刷新列表与详情页，原样纯文本显示、无弹窗（基础存储型 XSS 转义通过） |
| 资产搜索 | 右上角 `Search` 框 | 模糊查询 `LIKE` | — | — | **特殊字符与通配符实测（Day 5）**：输入 `%`、`_`、`'`、`\` 均返回 `200` 无 `500`（PDO 参数化防注入生效；`'` 返回 3.3 kB 可关联命中含单引号的 XSS 测试备注记录）；**但输入 `%` 和 `_` 响应均为 13.6 kB（与空搜索一致，直接漏出全表资产），说明后端未对 `LIKE` 通配符 `%`/`_` 做转义**（列为 Phase 2 缺陷报告候选 `CANDIDATE-02`） |

## 2. 权限矩阵与越权测试清单（已实测部分）
| 功能 / 页面 | 管理员 | 普通员工（`staff01`） | 未登录 / 水平越权 / API 绕过 |
| :--- | :---: | :---: | :--- |
| 创建资产页 `/hardware/create` | 允许 | 无菜单入口；直连 URL 返回 **HTTP `403 Forbidden`**（Day 4 F12 实证） | 待第 2 周接口测试补充 |
| 用户管理页 `/users` | 允许 | 无菜单入口；直连 URL 返回 **HTTP `403 Forbidden`**（Day 4 F12 实证） | 待第 2 周接口测试补充 |
| 他人资产 `/hardware/1` 与 `/hardware/1/edit` | 允许 | 直连 URL 均返回 **HTTP `403 Forbidden`**，未泄露资产详情或编辑框（Day 4 实证） | 待第 2 周测 API 水平越权 |
| `Pending` 资产强借 `/hardware/8/checkout` | 列表按钮置灰；直连 URL 返回 `302` 提示 `That asset is not available for checkout!` | 无权限 | **Day 6 靶点 2（拦截成功）**：`POST /api/v1/hardware/8/checkout` 返回 **HTTP `200 OK` 假象** + JSON `status: "error"`（`That asset is not available for checkout!`，`payload.asset: "ASSET-PENDING-01"`）；查库 `id=8` 仍为 `status_id=1`、`assigned_to=NULL`、`deleted_at=NULL`。*(顺带核出库内 `id=4`/`id=7` 为 `status_id=1` 却已挂借用人，印证 `CANDIDATE-01` 状态机绕过路径)* |
| 已借出资产删除（`ASSET-002`） | 列表删除按钮置灰（`This item cannot be deleted`），DB 无脏数据 | 无权限 | **Day 6 靶点 3（放行软删·正反向校验不对称）**：`DELETE /api/v1/hardware/3` 返回 HTTP `200 OK` + JSON `status: "success"`（`The asset was deleted successfully.`）；查库 `id=3` 写入 `deleted_at`、`assigned_to` 自动清空为 `NULL`、`status_id` 仍停在 `2`；`GET /api/v1/hardware` 总数 `6→5`；操作日志补记 `checkin from` + `delete` 双记录。结论：无静默丢账/脏关联，但与靶点 1 拦截策略不对称（需结合需求确认是否允许跳过手动归还直接删资产，且恢复时需留意 `status_id=2` 状态） |
| 禁用/删除名下有未归还资产的员工 | 允许禁用（资产不自动收回）；禁止删除（按钮置灰） | 无入口 | **Day 5（`TC-026`）**：向禁用员工 `disabled01`（`id=3`）借出资产 `id=7` 成功（By Design 缺离职禁借预警）；**Day 6 靶点 1（拦截成功）**：`DELETE /api/v1/users/2`（`staff01`）返回 **HTTP `200 OK` 假象** + JSON `status: "error"`（`This user still has 2 assets assigned. Please check their assets in first.`）；查库 `users.id=2` `deleted_at=NULL` 未被软删（待补核 `assets` 结果页 2 台在借记录未解绑） |
| 删除有关联资产的型号（Models） | 删除按钮置灰（`This item cannot be deleted`），点击无 F12 请求，`models.deleted_at` 为 `NULL` | 无权限 | **Day 6 靶点 4（拦截成功）**：`DELETE /api/v1/models/2`（库内关联 6 行含 3 活跃/3 已软删）返回 **HTTP `200 OK` 假象** + JSON `status: "error"`（`This model is currently associated with one or more assets and cannot be deleted...`）；查库 `models.id=2` `deleted_at=NULL`，无孤儿引用。*(报错仅写 `one or more assets` 未含具体台数，待白盒确认是否计入已软删资产)* |
| **API 鉴权与低权限垂直越权** | 管理员 Token 调 `GET /api/v1/hardware?limit=5` 返回 `200 OK`（`total` 与 `rows` 正常） | **Day 6 靶点 5（拦截成功 + 风控观察）**：普通员工 `staff01` 可登录 `/account/api` 自签个人 Token（**默认有效期 20 年，记为安全风控观察项**）；携其 Token 调 `DELETE /api/v1/hardware/8` 返回标准 **HTTP `403 Forbidden`** + `{"message": "This action is unauthorized."}`（待补查 `id=8` 未删并撤销测试 Token） | **Day 6 `401` 实测**：携 `Accept: application/json` 测 `No Auth` 与篡改 Token 末位字符，均返回标准 **HTTP `401 Unauthorized`** + 本地化 `{"error": "未授权或无访问权限。"}`，无 `302` 重定向或数据泄露 |
| **在借资产硬改 `Pending` 状态（`TC-029`）** | 编辑在借资产 `id=7`（`assigned_to=3`）改状态为 `Pending`（`id=1, deployable=0`）保存成功且未清空借出人；编辑页下方提示文案有偏差 | 无权限 | **Day 9 白盒证伪 → By Design（避坑标杆案例）**：核验容器内 `AssetsController.php` `update()`（第 `488～501` 行），代码明确仅在目标状态既非 `pending` 也非 `deployable`（如 `archived`/`undeployable`）时才清空 `assigned_to`/`assigned_type`/`accepted` 并自动归还，且第 `489` 行注释写明 `// Pending is allowed here`（用于支持待维修/待归还期间继续追踪持有人）。结论：**后端保留借用人属有意设计，避免误报垃圾 Issue**；仅编辑页静态文案提示可作低优体验观察 |

### 2.1 Snipe-IT API 错误响应结构实测备忘（后续 Newman / `pytest` 断言基准）
- **未认证 / 伪造 Token**：HTTP `401 Unauthorized` → `{"error": "未授权或无访问权限。"}`（本地化字段为 `error`，非 Laravel 默认 `message`）
- **低权限垂直越权**：HTTP `403 Forbidden` → `{"message": "This action is unauthorized."}`（字段为 `message`）
- **业务规则拦截（靶点 1/2/4）**：**HTTP `200 OK` 假象** → `{"status": "error", "messages": "...", "payload": ...}`（自动化脚本**严禁仅断言 HTTP 200**，必须联动断言 `status` / `messages` 与数据库落库结果）

## 3. 异常 / 并发专项核查清单
- [x] **双标签页并发抢占借出（已实测）**：同一台 `Ready to Deploy` 资产（`ASSET-003`）开双标签页均进入 Checkout 页；标签页 1 提交成功后，未刷新标签页 2 提交给另一人 → F12 返回 `302` 跳转 `/hardware`（`200`）并红字提示 `That asset is not available for checkout!`；Navicat 核对 `assets` 仅归属首人、`action_logs` 仅 1 条借出记录、`laravel.log` 无报错。
- [x] **F12 `Offline` 断网提交恢复（Day 8 实测通过）**：`Offline` 下点击 Save 被浏览器拦截报 `ERR_INTERNET_DISCONNECTED`；切回网络重提后 `assets` 仅新增 1 条完整记录（`id=9`，`ASSET-NET-01`，`model_id=2`，`status_id=2`，`deleted_at=NULL`），无重复或半截脏数据（可优化前端友好提示）。
- [x] **弱网连点 / 接口重放幂等性（Day 8 实测通过）**：`Slow 3G` 下连点 `/hardware/create`（`ASSET-IDEMP-01`）仅发出 1 次 `302` 提交；Postman 连续重放 `POST /api/v1/hardware/10/checkout` 2 次，首测 `200 status: "success"`、次测 `200 status: "error"`（`That asset is not available for checkout!`）；`action_logs` 仅 1 条 create（`id=38`）与 1 条 checkout（`id=39`）。
- [x] **Bearer Token 篡改与垂直越权（Day 6～7 实测）**：已完成 `No Auth` / 篡改 Token（`401` 本地化 `error` 字段）与普通员工垂直越权（`403` `message` 字段）；剩余 API 水平越权（如 `staff01` Token 调他人资产 `GET /api/v1/hardware/{id}`）待补测。
- [x] **畸形 CSV 批量导入与导出公式注入（Day 8 实测，挖出 4 项问题 + 1 项安全通过）**：上传 `02-test-cases/csv-samples/malformed-assets-utf8.csv`（7 行，未勾选更新现有数值），系统部分成功（4 拦 / 3 入库）：
  - **已拦截（3 类正常）**：`ASSET-001`（重复编号未覆盖，`id=1` 原记录未动）、`ASSET-CSV-EMPTY`（缺 `model_id`）、`ASSET-CSV-BADCOST`（负数 `-100`）；`ASSET-CSV-LONG`（超 255 字符）后端已拦但前端撑破表格。
  - **安全验证通过（CSV 公式注入）**：`ASSET-CSV-INJECT`（`id=13`）库内原值 `=1+1`，导出 CSV 原始文本已自动转义为 `'=1+1`（防 Excel 执行公式）；*(待复核：`notes` 列本次 3 条入库均为 `NULL` 且导出默认未含 `notes`，`notes` 中的 `=SUM(1,2)` 尚未闭环)*。
  - **`CSV-01`（中高 · 数据完整性缺陷）**：非法文字金额 `abc`（`ASSET-CSV-TEXTCOST`）**零报错被静默置为 `purchase_cost = NULL` 入库（`id=12`）**，与单条创建及 `-100` 校验不一致。
  - **`CSV-02`（中高 · 接口状态码异常）**：导入接口 `POST /api/v1/imports/process/1` 在存在校验失败行时返回 **`500 Internal Server Error`**（非 `422`/`400`）。
  - **`CSV-03`（一般 · UI/可用性）**：报错表 `#errors-table` 未对超长无空格字符串做换行/截断，第 0 列撑宽至 **`2758px`** 导致右侧列溢出；`ASSET-CSV-EMPTY` 的 Item 列为空且缺 `asset_tag`/行号。
  - **`CSV-04`（低 · 导出格式规范）**：导出 CSV 末尾混入底部合计行 `,,,,,,1000.00,,,1000.00`。
