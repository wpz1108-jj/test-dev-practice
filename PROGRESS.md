# 25 天 QA 实战进度追踪（最新：Day 9 完成，准备开启 Day 10）

- **近期完成（Day 9，12/23）**：
  - **SQL 脱稿盲写（`1 + 2` 进阶换挡首日）**：
    - 首次实操 `CASE WHEN` 条件分组统计与三表联查 + 历史冷门混搭抽查（`LEFT JOIN ... IS NULL` + `AVG(IFNULL)` 标量子查询），自评批改定位 5 项错因：`usrsname` 拼写（`C2`）、`is in` 语法错（`K10`）、`CASE WHEN` 不完整/误放 `GROUP BY` 下且错用 `HAVING` 替代行级条件聚合（新增 `K11` + `K6`）、`COUNT(*)` 替代 `COUNT(assets.id)`（`K7` 回潮）、标量子查询漏 `IFNULL`（`K3`）；其余 `LEFT JOIN ... IS NULL` 反查、`S2` 主表方向、`K1` `ON ... AND` 与三表 `INNER JOIN` 骨架通过。
  - **Python `pymysql` 直连 MariaDB 核验（20～25 行，一次跑通）**：
    - 实测核实本机 `snipeit_db` 容器实际映射端口为 **`13306`**，补装 `pymysql` 后独立补全并跑通 [day9_db_check.py](03-api-and-ai-tests/pytest-scripts/day9_db_check.py)（`DictCursor` + `%s` 参数化 + 环境变量注密 + `finally: conn.close()` + 2 条 `assert`），真库自动复现 `CSV-01`（`id=12`, `purchase_cost: None`），`exit code 0` 验收通过。
  - **白盒深挖 + GitHub Issues 查重 + 5 份缺陷/观察报告落盘（`04-bug-reports/`）**：
    - **亲手撰写标杆报告**：[BUG-001](04-bug-reports/BUG-001-csv-import-non-numeric-cost-silently-nullified.md)（`CSV-01` 非数字金额 `abc` 静默置空 `NULL` 入库，三组对照 + `pymysql` 自动化验库 + `SnipeModel.php` L70～84 & `Helper.php` L760～773 `floatval("abc") -> 0.0 -> null` 完整根因链）；
    - **白盒横向排查 + AI 格式化 + 人工 Review 落盘**：[BUG-002](04-bug-reports/BUG-002-csv-import-validation-returns-500.md)（`CSV-02` `ImportController.php` L424 业务校验失败硬返 `500`，并横向排查同文件 L256 存储写入失败留 `500` 合理、L307 缺文件/越权宜改 `404`、改 L424 前先核前端报错表兼容，客观定级 Medium/P2）、[BUG-003](04-bug-reports/BUG-003-asset-search-like-wildcards-unescaped.md)（`CANDIDATE-02` 搜索 `%`/`_` 未转义 `LIKE` 通配符）、[BUG-004](04-bug-reports/BUG-004-csv-import-error-table-overflow-and-missing-locator.md)（`CSV-03` 报错表 `2758px` 溢出缺行号/`asset_tag`）及 [OBS-001](04-bug-reports/OBS-001-risk-observations-and-by-design-exclusion.md)（`CANDIDATE-01` 白盒证伪 By Design 归档 + 靶点 3/1 不对称 + 20 年 Token + `CSV-04` 合计行）。
  - **随堂八股与预习**：完成“接口幂等性、防重放与弱网测试点”双层教学与订单支付防重口述检验（纠偏 3 点：对研发先肯定再补风险、补充弱网自动重试与多端/多标签并发场景、查库明确“流水/余额/状态”+ DB 唯一索引/乐观锁兜底）；完成 `SnipeClient` 面向对象封装双层预习（因时间较晚，实敲留待 Day 10）。
- **当前薄弱点与关注项**：
  - **SQL**：`K11`（`CASE WHEN` 完整写法放 `SELECT`，勿用 `HAVING` 替代行级条件聚合）、`K7`（`LEFT JOIN` 必用 `COUNT(右表.id)`）、`K10`（只有 `IN`，无 `IS IN`）、`K3`（`AVG(IFNULL(col, 0))`）、`C2`（拼写与 `COUNT(` 无空格）；
  - **Python**：`pymysql` 直连验库已过关，Day 10 补敲 `SnipeClient` 最小请求类 + `pytest` 最小闭环预热。
- **被测系统状态**：Snipe-IT `v8.8.6`（`localhost:8000`）+ MariaDB `11.8.10`（宿主机实际端口 **`13306`**）运行稳定；Phase 2 核心缺陷单（`BUG-001`～`BUG-004` + `OBS-001`）已全部落盘。
- **Day 10 第一步任务（12/24，Phase 2 收尾日 + 🔔 Day 10 体感检查点）**：① **P0**：SQL `1+2` 脱稿验收（专攻 `K11` `CASE WHEN` + `K7` + `K10` + `K3` + 三表联查，并附原始 SQL 核验 `K1`/`S4`/`C4` 冲绿灯）；② **P1**：亲手敲完 `day9_snipe_client.py`（面向对象封装最小 `SnipeClient`）+ `pytest` 最小闭环预热（`assert` + 最简 `fixture`）；③ **P2**：补测 `staff01` API 水平越权（`GET /api/v1/hardware/{他人id}`）完成 Phase 2 权限矩阵收口，收尾主动触发 **Day 10 体感检查点**校准 Phase 3 节奏。
