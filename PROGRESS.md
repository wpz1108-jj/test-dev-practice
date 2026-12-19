# 25 天 QA 实战进度追踪（最新：Day 5，Phase 1 收官）

- **今日完成（Day 5，12/19）**：
  - **每日硬任务**：完成 3 道 SQL 脱稿盲写与 Navicat 真库订正（完整归档新暴露的 `K10` 列表子查询与 `OR` 布尔陷阱）；完成 Python 第 2 课函数封装与 `try/except` 异常处理 6 组用例全通过，并追加至 `daily-study-notes.md`。
  - **作战计划高强度升级**：按“去重复码字水分、全押面试硬核技能”重修 `PLAN.md`，写入 3 条【执行留意项 & 体感检查点】（负荷优先级与 Day 6/7/10/11 主动体感询问、轻度看 Laravel 源码 30 分钟指路防迷路、Locust 压测与 MySQL 行锁实验拆分）。
  - **Phase 1 用例收口与高风险挖雷**：将 `02-test-cases/core-test-cases.csv` 扩充至 **52 条**（7 大风险模块零凑数），完成 4 项高风险实测，挖出 **2 个真缺陷候选**（`CANDIDATE-01`：编辑在借资产 `id=7` 硬改 `Pending` 成功制造 `deployable=0` 但 `assigned_to=3` 状态机矛盾 + 编辑页提示文案异常；`CANDIDATE-02`：搜索框 `%`/`_` 未做 `LIKE` 通配符转义直接返回 `13.6 kB` 全表）及 1 项 By Design 业务风控辨析（`activated=0` 仅控登录权限）。
- **暴露薄弱点（重点攻坚）**：
  - **SQL 脱稿 0/3 一次通过（第一优先级攻坚）**：`deleted_at IS NULL` 不再写反，且 `K8`/`C1` 已连续 2 天零失误（明日再稳即转绿灯）；但仍集中命中 `K1/K2`（`LEFT JOIN` 与 `ON ... AND`）、`S1`（`ON` 外键错连）、`S3`（缺 `GROUP BY` 条件反射）、`K10`（列表子查询外层未用外键 `status_id`、`WHERE name = 'A' OR 'B'` 布尔陷阱）、`S5`（求和误用 `COUNT`、`>=` 漏等号）及 `C5`（中文别名误套单引号应为反引号 `` ` ``）。
- **被测系统状态**：Snipe-IT v8.8.6（`localhost:8000`）+ MariaDB 11.8.10（`localhost:3307`）运行稳定；已锁定 2 个 Phase 2 缺陷报告/源码核验种子（`TC-029` 在借改 `Pending`、`TC-034` 搜索通配符未转义）及 3 个 Postman 绕过前端置灰靶点（`DELETE /api/v1/users/{id}`、`POST /api/v1/hardware/8/checkout`、`DELETE /api/v1/models/{id}`）。
- **Day 6 第一步任务（12/20，Phase 2 开启）**：① **每日硬任务**：SQL 脱稿 3 题（`K8`/`C1` 冲连续 3 天转绿灯 + 专盯 `K1/K2/S1/S3/K10/C5`）+ Python 日练（用 `requests` 带 Bearer Token 调本地 Snipe-IT 接口断言）+ 随堂八股（Cookie/Session/Token/JWT + `401/403`）；② **Postman 越权与绕过攻防（1 天打透）**；③ 🔔 **收尾主动执行 Day 6 体感负荷检查点**。
