# 25 天 QA 实战进度追踪（最新：Day 8 完成，准备开启 Day 9）

- **近期完成（Day 8，12/22 ～ 12/23 午间收口）**：
  - **SQL 脱稿盲写（基础三题型收官，速度显著提升）**：
    - `K2`（`LEFT`/`INNER` 选择）、`S3`（`GROUP BY` 条件反射）、`C5`（引号/反引号）**连续 3 天零失误正式升级 `🟢 已通关`**（累计通关 7 项）；`K6`/`K7`/`S1`/`S5` 全部脱红转黄；
    - 仅剩 2 处微瑕：`count (assets.id)` 函数与左括号多空格（`C2`）及 `status_labels.name is (...)` 误用 `IS` 替代 `IN`（`K10`）；Day 9 起正式换挡为 **`1 + 2` 进阶模式**（1 道历史冷门混搭抽查 + 2 道新梯度：`CASE WHEN` 条件统计与三表联查）。
  - **Python 实敲 `laravel.log` 报错统计（20～25 行）**：
    - 亲手补全并跑通 [day8_log_analyzer.py](03-api-and-ai-tests/pytest-scripts/day8_log_analyzer.py)（基于 [sample_laravel.log](03-api-and-ai-tests/pytest-scripts/sample_laravel.log)），6 处核心逻辑一次写对（过滤 `.ERROR:` 防误算堆栈、`split` 切分、`dict.get(msg, 0) + 1` 累加、`sorted` 降序 + 2 条 `assert`），输出 `total=6`、Top 1 `3次`、`exit code 0`。
  - **3 项异常专项 + 畸形 CSV 导入攻防（落盘至 [boundary-and-auth-checklist.md](02-test-cases/boundary-and-auth-checklist.md)）**：
    - `Offline` 断网提交恢复、弱网连点 `/hardware/create`、Postman 连续重放 `checkout` 幂等性全部通过（DB 无重复/残缺脏数据）；
    - 上传 [malformed-assets-utf8.csv](02-test-cases/csv-samples/malformed-assets-utf8.csv)（7 行，部分成功 4 拦 / 3 入库），**导出 CSV 公式注入防护通过**（`=1+1` 自动中和为 `'=1+1`），并实测挖出 **4 项真问题**：`CSV-01`（非数字 `abc` 零报错静默置空 `NULL` 入库，`id=12`）、`CSV-02`（`POST /api/v1/imports/process/1` 校验失败返回 **`500 Internal Server Error`**）、`CSV-03`（`#errors-table` 未换行撑宽至 `2758px` 溢出且缺行号/`asset_tag`）、`CSV-04`（导出 CSV 末尾混入底部合计行）。
  - **30 分钟限时 Laravel 白盒源码核验（重大避坑战果） + 随堂八股**：
    - 核验容器内 `AssetsController.php` `update()`（第 `488～501` 行），证实 `CANDIDATE-01`（在借资产改 `Pending` 未清空 `assigned_to`）系代码刻意排除 `pending`（第 489 行注释 `// Pending is allowed here`，仅 `archived`/`undeployable` 触发自动归还），**定性为 By Design，成功避免误报垃圾 GitHub Issue**；
    - 完成前后端 Bug 定界全链路随堂八股口述检验，并将“先听懂 → 再稍专业表达”双层教学规则固化至 `PLAN.md`。
- **当前薄弱点与关注项**：
  - **SQL**：`COUNT(` 紧贴无空格、`IS` 仅判空/布尔而集合必用 `IN`；明日进入 `CASE WHEN` 与三表联查新梯度需稳住准确率；
  - **Python**：`dict` 概念表述已纠偏（`msg` 是 `key`、次数是 `value`，`dict[key]` 缺失会报 `KeyError`，`.get(key, 0)` 提供默认返回值 `0`），明日继续保持 20～25 行实敲节奏（`pymysql` 直连查库）。
- **被测系统状态**：Snipe-IT v8.8.6（`localhost:8000`）+ MariaDB 11.8.10 运行稳定；库内现有 `id=9`（`ASSET-NET-01`）、`id=10`（`ASSET-IDEMP-01`）、`id=11～13`（CSV 实测入库）；**真正站得住脚的 Phase 2 缺陷报告靶点已锁定**：`CSV-01`（`abc` 静默置空）、`CSV-02`（导入校验返 `500`）、`CANDIDATE-02`（搜索 `%`/`_` 通配符未转义）、`CSV-03`（报错表 `2758px` 溢出）及靶点 3 正反向校验不对称观察。
- **Day 9 第一步任务（12/23）**：① **P0**：SQL `1+2` 换挡升级（1 道冷门混搭 + `CASE WHEN` + 三表联查）；② **P1**：Python `pymysql` 直连 MariaDB 查库核验脚本（20～25 行）；③ **P2**：真缺陷 GitHub Issues 查重 + **亲手撰写 1～2 份标杆缺陷报告**（优先 `CSV-01` / `CSV-02` / `CANDIDATE-02`），其余由 AI 格式化落盘至 `04-bug-reports/` + 人工逐字 Review。
