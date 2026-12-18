# 核心业务流与测试点脑图（Markdown 大纲版）

> **使用提示**：可直接在 VS Code 中配合 Markmap 插件预览为脑图，或导入 XMind。请在第 1 周后半段亲自体验系统后逐模块补全。

# Snipe-IT 核心测试点

## 1. 认证与权限模块
### 注册 / 登录 / 登出
- 正常流：管理员与普通员工账号创建并登录（查 `users` 表 `activated=1`）
- 异常流：取消勾选允许登录禁用账号（查 `users` 表 `activated=0`）
- 边界值：
### 角色与权限控制（RBAC）
- 垂直越权（前端 + 后端已实测）：普通员工 `staff01` 登录后不可见后台管理菜单；使用 **Chrome 无痕窗口隔离 Cookie** 后，直接访问 `/hardware/create` 与 `/users` 均被后端拦截提示无权限
- 水平越权 / API 绕过前端置灰按钮：（待后续接口测试阶段实测补充）

## 2. 核心业务主链路 A（资产配置与借还生命周期）
### 创建 / 编辑 / 删除 / 查询
- 正常流：新建分类、型号及资产并完成借出与归还（查 `categories`、`models`、`assets` 表）
- 边界值：
- 状态流转：`Pending` 不可借出，`Ready to Deploy` 可借出；借出后按钮变 `Checkin`，归还后变回 `Checkout`（查 `status_labels`、`assets.status_id`）
- 数据落库核验点：借出后 `assets.assigned_to` 变为员工 ID 且 `action_logs` 新增 `checkout`；归还后 `assigned_to` 置空且新增 `checkin`

## 3. 核心业务主链路 B（员工自助申请与离职/禁用校验）
- 自助申请：资产勾选 `Requestable` 后普通员工可见（查 `assets.requestable=1`）
- 禁用校验：名下有未归还资产时允许禁用员工，资产不自动归还（查 `users.activated=0`、`assets.assigned_to` 不变）
- 删除校验：名下有未归还资产时禁止删除员工，提示 `This item cannot be deleted`（查 `users.deleted_at` 为空）

## 4. 边界值、安全与并发实测（Day 3 已完成首轮）
- 唯一键与空格去重：`asset_tag` 重复及前后加空格（`' ASSET-001 '`）均被后端拦截
- 金额边界与数据库极限：`purchase_cost` 拦截 `-100`；允许 14 位大额入库（兼容国际多币种大面额，属 By Design）；20 个 `9` 被友好拦截在 `DECIMAL(20,2)` 上限 `999999999999999999.99`（无 500 溢出，校验通过）
- XSS 转义：`notes` 输入 `<script>alert('xss')</script>` 刷新后原样纯文本渲染，无弹窗
- 双标签页并发抢占借出：第二人提交返回 `302` + `That asset is not available for checkout!`，`assets` 与 `action_logs` 无脏数据、`laravel.log` 无报错
- 后续待测专项：API 绕过前端校验、弱网/断网、CSV 批量导入边界（第 2 周开展）
