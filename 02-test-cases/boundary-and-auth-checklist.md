# 边界值与权限越界核查清单

> **更新进度**：Phase 1（Day 3～Day 5）已完成核心字段边界、软删除复用与恢复冲突、未来日期、小数精度、XSS、垂直/水平越权（403 实证）、无物理外键删型号 UI 拦截、禁用员工借出、**在借资产改 `Pending` 状态矛盾**、**搜索框 `LIKE` 通配符 `%`/`_` 未转义**及双标签页并发借出实测。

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
| `Pending` 资产强借 `/hardware/8/checkout` | 列表按钮置灰；直连 URL 返回 `302` 提示 `That asset is not available for checkout!` | 无权限 | 记 `id=8`，Day 6 用 Postman 测直调 API 绕过 |
| 已借出资产删除（`ASSET-002`） | 列表删除按钮置灰（`This item cannot be deleted`），DB 无脏数据 | 无权限 | Day 6 用 Postman 测绕过前端直调 `DELETE` API |
| 禁用/删除名下有未归还资产的员工 | 允许禁用（资产不自动收回）；禁止删除（按钮置灰） | 无入口 | **Day 5 反向追测（`TC-026`）**：向已禁用员工 `disabled01`（`id=3`）借出新资产 `id=7` 仍直接成功（`activated=0` 仅控制登录权限属 By Design，但缺离职禁借预警）；Day 6 用 Postman 测强删员工 API |
| 删除有关联资产的型号（Models） | 删除按钮置灰（`This item cannot be deleted`），点击无 F12 请求，`models.deleted_at` 为 `NULL` | 无权限 | Day 6 用 Postman 测直调 `DELETE /api/v1/models/{id}` 验证无物理外键下的后端拦截 |
| **在借资产硬改 `Pending` 状态（`TC-029`）** | 编辑在借资产 `id=7`（`assigned_to=3`）改状态为 `Pending`（`id=1, deployable=0`）**直接保存成功且未清空借出人**，编辑页下方提示文案亦异常；DB 出现 `deployable=0` 但 `assigned_to=3` 的**状态机数据矛盾** | 无权限 | **高价值候选缺陷（`CANDIDATE-01`）**：Phase 2 重点查 Laravel `AssetsController@update` 源码并在 GitHub Issues 查重 |

## 3. 异常 / 并发专项核查清单
- [x] **双标签页并发抢占借出（已实测）**：同一台 `Ready to Deploy` 资产（`ASSET-003`）开双标签页均进入 Checkout 页；标签页 1 提交成功后，未刷新标签页 2 提交给另一人 → F12 返回 `302` 跳转 `/hardware`（`200`）并红字提示 `That asset is not available for checkout!`；Navicat 核对 `assets` 仅归属首人、`action_logs` 仅 1 条借出记录、`laravel.log` 无报错。
- [ ] 表单连续快速点击 / 接口幂等性重放（第 2 周实测）
- [ ] F12 Network 模拟 `Slow 3G` / `Offline` 提交恢复表现（第 2 周实测）
- [ ] Bearer Token 过期 / 篡改与水平越权测试（第 2 周实测）
