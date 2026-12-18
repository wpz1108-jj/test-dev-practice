# 25 天 QA 实战进度追踪（最新：Day 4）

- **今日完成（Day 4，12/18）**：
  - **每日硬任务**：完成 3 道 SQL 脱稿盲写（批改订正后在 Navicat 真库跑通）；完成 Python 第 1 课 2 道 JSON/字典/列表实操小题。
  - **Linux 20 命令通关**：在 WSL 终端练熟剩余 9 个命令（`ping`/`curl`/`telnet`/`netstat`/`df`/`free`/`chmod`/`tar`/`vim`），并补充归档至 `daily-study-notes.md`。
  - **高密度核心用例与实测挖雷**：沉淀首批 **25 条**核心用例至 `02-test-cases/core-test-cases.csv`（采用“人控思维与实测 + AI 格式化落盘”提效模式）；完成 7 项高风险实测（`staff01` 垂直/水平越权均 F12 `403` 拦截、`Pending` 资产 URL 强借 `302` 拦截、在借资产 `ASSET-002` UI 置灰禁删、软删除编号复用后 `Restore` 冲突触发 `302` 唯一性拦截无 500/双活重名、未来采购日期 `2029-01-01` 静默落库、`12.345` 四舍五入为 `12.35`）。
- **暴露薄弱点（重点攻坚）**：
  - **SQL 脱稿 0/3 一次通过**：暴露 4 个关键问题——3 题均将“未软删除”写反成 `deleted_at IS NOT NULL`（应为 `IS NULL`）、**缺乏写 `GROUP BY` 的条件反射意识**（含误将表名 `models` 放进 `GROUP BY`）、`LEFT JOIN` 右表条件仍放进 `WHERE`（`K1`）、`ON` 误连 `id=id`（`S1`）与 `COUNT` 选错 `department_id`（`K7`）；好在 `K8`（单层 `WHERE`）和 `C1`（末尾多逗号）今天零失误，已升为 `🟡 观察中`。
  - **Python 语法**：具备 C++ 编程基础，能看懂代码逻辑，后续按实战任务边用边熟。
- **被测系统状态**：Snipe-IT v8.8.6（`localhost:8000`）+ MariaDB 11.8.10（`localhost:3307`）运行稳定；Web 端垂直/水平越权、状态机 URL 强借、软删除恢复唯一性冲突拦截均正常；未来采购日期无校验、禁用有在借资产员工不自动收回均归档为业务风险关注点；已记下 `Pending`（`id=8`）与在借资产强删留待 Day 6 用 Postman 测 API 绕过。
- **Day 5 第一步任务（12/19）**：① **每日硬任务**：AI 读取 `sql-error-notebook.md` 定向出 2～3 题专攻 `deleted_at IS NULL` + `GROUP BY` 条件反射 + `K1`（`ON ... AND`）+ `S1`（`*_id`）+ Python 第 2 课（函数封装与异常处理）；② **补齐 Phase 1 收尾**：将 `core-test-cases.csv` 从 25 条扩展至 **50～60 条**（补齐跨模块联动、并发/重复点击、CSV 导入前置边界、账号状态权限等高价值点），并完成未测项实测与阶段 Git 提交。
