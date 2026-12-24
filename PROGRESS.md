# 25 天 QA 实战进度追踪（最新：Day 10 完成 · Phase 2 收官，准备开启 Day 11 / Phase 3）

- **近期完成（Day 10，12/24，Phase 2 收尾 + 体感检查点）**：
  - **SQL 脱稿盲写（`1 + 2` 第 2 日）**：
    - **真实进步**：`K3`（`AVG(IFNULL)`）、`K10`（纯 `IN` 无 `IS IN`）、`K7`（`LEFT JOIN` 计数未回潮 `COUNT(*)`）今日均未犯；
    - **暴露硬伤**：`K6 + K11` 连续两天混用（题 2 仍用 `COUNT(purchase_cost)` + `HAVING >= 3000` 代替 `SELECT` 中的 `SUM(CASE WHEN ...)`）；`K4`（题 1 在 `WHERE` 中直接写 `AVG(...)` 且塞进状态子查询，未单开独立标量子查询）；`S1` 回潮（外键错写 `assets.id` 替代 `assets.status_id`）+ 题 1 明细列错写 `COUNT(purchase_cost)` + 题 3 `GROUP BY` 手滑成 `ORDER BY`。
  - **Python / `pytest` 认知破冰与最小预热落盘**：
    - 彻底打通大局地图：`pymysql` = 代码版 Navicat、`requests` = 代码版 Postman、`requests.Session()` = Postman 公共文件夹存 Token、`.json()` 转字典 + `isinstance(..., list)` 验类型、`pytest` = 自动监考与报告工具、`@pytest.fixture` = 考前统一发工具箱；
    - 归档 [day9_snipe_client.py](03-api-and-ai-tests/pytest-scripts/day9_snipe_client.py)，并在“1 示范 + 1 照改”模式下独立正确完成 [test_day10_warmup.py](03-api-and-ai-tests/pytest-scripts/test_day10_warmup.py) 中 5 行 `test_get_csv_asset(client)` 逻辑编写（本机已核实预装 `pytest 7.4.4`，代码逻辑验收通过，待 Day 11 搭骨架时一并 `pytest -v` 实跑验证）。
  - **🔔 Day 10 体感检查点核心复盘与方法升级（已固化至 `PLAN.md`）**：
    - **真实反馈**：技术内容难度可接受，当日实际专注仅耗约 **2 小时**（远未触及 3.5～4 小时上限）；瓶颈在于强迫从空白硬写陌生库脚手架导致反复问 AI 效率低；优化方向明确为**“去掉低效憋代码内耗，把省出的时间用于增加高密度输入（多看示范/正反例、多讲透原理）+ 轻量理解型例题巩固”**；
    - **节奏校准**：从 Day 11 起执行 **A/B 分层提效 + 适当加量**——A 类脚手架（`pytest` 骨架、`conftest.py`/`yield`、`requests.Session`、`pymysql`、Locust 等）由 AI 先给大局地图 + 完整示范/正反例 + 详尽双层讲解，本人实跑 + 多组轻量理解型改写/挑刺纠偏 + 口述验真懂；B 类（SQL 脱稿 + 10～15 行基础 Python/笔试思维小题）保轻练加深理解；每日量可适当增加至覆盖 SQL + 工程详讲实操 + 1～2 个八股/场景题 + 1 道笔试基础思维例题。
  - **Phase 2 留白处理**：`staff01` API 水平越权（`GET /api/v1/hardware/1`）顺延至 Day 11 直接写进 `pytest` 自动化用例一并实测闭环，无需再单独开 Postman 重复操作。
- **当前薄弱点与关注项**：
  - **SQL**：头号顽疾是 **`K6 + K11`（混淆“其中 XX 的台数”=`CASE WHEN` 与“只保留 >= N 的组”=`HAVING`）** 与 **`K4`（`WHERE` 禁写聚合函数，标量子查询必独立开括号）**，外加 `S1` 外键回潮；建议从 Day 11 起直接发原始 SQL 批改，连带复验 `K1`/`S4`/`C4` 正式转绿灯；
  - **Python / `pytest`**：已切换到高效 A/B 分层学法，重点保“真懂每一行 + 能挑 AI 错 + 能改业务断言”。
- **被测系统状态**：Snipe-IT `v8.8.6`（`localhost:8000`）+ MariaDB `11.8.10`（宿主机实际端口 **`13306`**）运行稳定；本机 Anaconda 已具备 `requests`、`pymysql`、`pytest 7.4.4`；Phase 2 产出（Postman/Newman 集合 + `BUG-001`～`BUG-004` + `OBS-001`）全部封箱完毕。
- **Day 11 第一步任务（12/25，Phase 3 启动日 + 🔔 Day 11 体感检查点）**：① **P0**：SQL `1+2` 脱稿盲写（贴原始 SQL 批改，专治 `K6+K11`、`K4` 独立标量子查询、`S1` 外键，并验 `K1`/`S4`/`C4` 冲绿）；② **P1**：按新 A/B 分层法启动 `pytest` 最小工程骨架（先跑通 `test_day10_warmup.py`，再由 AI 给出最简分层结构 `api_client.py` + `db_util.py` + `conftest.py` 含 `yield` 清理脏数据并逐行讲透 → 本人实跑 + 轻量改写 2～3 条用例含 `staff01` API 水平越权与查库断言 + 口述验真懂）；③ **P2**：Navicat 实跑 `EXPLAIN` 分析 1 条 Snipe-IT 联查 SQL（`type` / `key` / `Extra`）。
