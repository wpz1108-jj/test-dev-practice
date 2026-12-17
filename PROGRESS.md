# 4 周 QA 实战进度追踪（最新：Day 3）

- **今日完成**：完成 HTTP（`401/403`、`500/502/504`）与数据库三键辨析；在 `snipeit_app` 容器终端练熟 Linux 第 1、2 组 11 个高频命令；对 Snipe-IT 完成重复编号去空格、金额边界（`-100` / 14 位大数 / 20 个 `9` 卡在 `DECIMAL(20,2)`）、XSS 转义、双标签页并发抢占借出（F12 + 查库 + `laravel.log` 三证合一）实测；在 Navicat 真库跑通 3 条多表联查/聚合 SQL 并更新了 `boundary-and-auth-checklist.md` 与 `business-mindmap.md`。
- **暴露薄弱点（重点复盘）**：HTTP `403` 曾误记为 `402`、数据库无唯一键的静默脏数据后果曾判断反；Linux 命令漏空格（`ls-la`）；真库手写多表 SQL 易踩 `1054`（别名与原表名混用/叠加）、`1052`（`ON` 漏表名前缀）、漏写 `LEFT JOIN` 及拼写失误（已在真库全部定位跑通）。
- **被测系统状态**：Snipe-IT v8.8.6（`localhost:8000`）+ MariaDB 11.8.10（`localhost:3307`）运行稳定；已验证后端对双标签页并发借出、XSS 与 `DECIMAL(20,2)` 上限均有防护，但金额缺业务合理上限、禁用有在借资产员工不自动收回。
- **Day 4 第一步任务**：上午按 `PLAN.md` 攻克 **Linux 第 3、4 组 9 个高频命令实敲验收**（网络 `ping`/`curl`/`telnet`/`netstat` + 资源与操作 `df`/`free`/`chmod`/`tar`/`vim`）与 **15 分钟真库 SQL 防错复训**；下午开始沉淀 **高密度核心测试用例**（`02-test-cases/core-test-cases.csv`，目标聚焦状态机、边界、越权与跨模块异常）。
