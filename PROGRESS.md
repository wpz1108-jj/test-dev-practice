# 25 天 QA 实战进度追踪（最新：Day 10 晚间抢跑完成 Day 11 P1 代码与原理，明日有事轻量接续）

- **近期完成（Day 10 晚间抢跑，12/24 19:19～20:05，实际耗时 ~35～40 分钟）**：
  - **提前完成 Day 11 P1（`pytest` 四层工程骨架代码落地 + 原理与 AI 挑刺验收）**：
    - 在 [03-api-and-ai-tests/pytest-scripts/framework/](03-api-and-ai-tests/pytest-scripts/framework/) 落地完整分层骨架（`pytest.ini`、`api_client.py`、`db_util.py`、`conftest.py`、`test_assets_core.py`，共 7 条用例，涵盖：临时造数 `yield` 清理 + 借还查库闭环、`@pytest.mark.parametrize` 3 靶点防 200 假象、`401` 未授权、`staff01` `403` 水平越权、以及本人照改补写的 6 行 `test_bug001_csv_text_cost_null_in_db`）；
    - **原理验收与纠偏**：`yield` + `try...finally` 异常安全清理回答完全正确；纠偏两处认知——① 业务拦截不是 `5xx`，Snipe-IT 返回 HTTP `200` 假象，AI 只写 `assert status_code == 200` 会导致**假通过漏报 Bug**且**漏查数据库落库**；② `db_util.py` 加 `autocommit=True` 是防 MySQL InnoDB `REPEATABLE READ` 默认隔离级别读到旧快照导致假失败；
    - **实事求是状态标注**：当前 `test_day10_warmup.py` 与 `framework/test_assets_core.py`（7 条用例）均为**“代码逻辑完成，尚未开 Docker 实跑验证”**，待方便开 Docker 时在 PyCharm 一键跑出真绿灯再标已跑通。
  - **重要协作规范更新（已固化至 `PLAN.md`，新对话必读）**：
    - **实测耗时基线重标**：纠正此前估时虚高 1.8～2 倍的问题（实测：SQL 3 题 25～35m、A 类工程模块 30～35m / 含实跑 40～45m、单块八股 15～20m、笔试思维小题 15～20m），后续完整日按此真实基线排足 3.5～4 小时高密度任务；
    - **PyCharm 规范**：凡需阅读、理解或微改 Python/`pytest` 代码，一律引导在 PyCharm 中打开与运行，避免在终端看无行号代码。
- **Day 10 日间完成回顾（12/24 午间，Phase 2 收官 + 体感检查点）**：
  - SQL `1+2` 第 2 日（`K3`/`K7`/`K10` 改善；`K6+K11`、`K4`、`S1` 待围剿）；打通自动化大局地图（`pymysql`=代码版 Navicat、`requests`=代码版 Postman、`pytest`=自动监考与报告工具），完成 `day9_snipe_client.py` 归档与 `test_day10_warmup.py` 逻辑编写，并固化 A/B 分层高效学法。
- **当前薄弱点与关注项**：
  - **SQL**：头号顽疾仍是 **`K6 + K11`（“其中 XX 的台数”=`SELECT` 的 `CASE WHEN` vs “只保留 >= N 的组”=`HAVING`）** 与 **`K4`（`WHERE` 禁直接写聚合函数，标量子查询必独立开括号）**，外加 `S1` 外键回潮；明日提交原始 SQL 批改，连带复验 `K1`/`S4`/`C4` 冲绿；
  - **工程实跑待补闭环**：`framework/test_assets_core.py`（7 条用例）需在开启 Docker Desktop 后于 PyCharm 实跑一次拿真绿灯。
- **被测系统状态**：Snipe-IT `v8.8.6`（`localhost:8000`）+ MariaDB `11.8.10`（宿主机实际端口 `13306`），当前 Docker Desktop 未启动；本机 Anaconda 已齐备 `requests`、`pymysql`、`pytest 7.4.4`。
- **Day 11 剩余任务入口（12/25，本人明日有事，轻量碎片推进，总计约 45～55 分钟）**：
  1. **P0（25～35m）**：SQL `1+2` 脱稿盲写 3 题（贴原始 SQL 批改，专治 `K6+K11`、`K4`、`S1` 并验 `K1`/`S4`/`C4` 冲绿）；
  2. **P2（15m）**：学习并完成 MySQL 索引原理、`EXPLAIN`（`type`/`key`/`rows`/`Extra`）与 6 大索引失效 3 道快答理解题（今晚暂未看，留待明日）；
  3. **P1 实跑收口（5m，有开电脑时顺手做）**：开 Docker 在 PyCharm 跑通 `framework/test_assets_core.py` 拿真绿灯（并视情况触发 Day 11 体感复盘）。
