# 25 天 QA 实战进度追踪（最新：Day 11 完成，准备开启 Day 12）

- **近期完成（Day 11，12/25，含昨夜抢跑 P1 + 今日 P0/P2）**：
  - **SQL 脱稿盲写（重大突破：零概念盲区、零审题偏差！）**：
    - 提交 3 条原始 SQL 逐字核验，所有概念逻辑、表关联与审题 **100% 全对**（彻底打通 `CASE WHEN` vs `HAVING`、`WHERE` 独立标量子查询、`AVG(IFNULL)`、三表 `INNER JOIN`、外键对齐）；
    - **`K1`（左 `WHERE` 右 `ON`）、`S4`（软删除同步）、`C4`（多表表前缀）正式升级 `🟢 已通关`**（累计通关跃升至 **10 项**！）；`K4`/`K6`/`K11`/`S1` 全部脱红转黄；`K3`/`K7`/`K10` 推进至 **连续 2 天零失误**；
    - 仅余 2 处纯手滑语法细节：题 1 `from model` 漏 `s`（`C2`）、题 2/3 `SELECT` 换行写时漏列间英文逗号 `,`（`C1` 扩展防错）。
  - **MySQL 索引、`EXPLAIN` 与 6 大索引失效（Day 11 P2）**：
    - 完成双层高密度精讲与 3 道快答题检验：题 2（`varchar` 漏单引号触发隐式类型转换失效）答对；精准揪出并纠偏 2 处概念卡点——① 联合索引 `(model_id, status_id)` 跳过最左列只查 `status_id = 2` 违背最左前缀原则不走索引；② 二级索引 `idx_tag (asset_tag)` 叶子节点自带 `(asset_tag, 主键 id)`，查 `SELECT id, asset_tag` 无需回表 = 覆盖索引 = `Extra: Using index`（2 句 10 秒复验留至 Day 12 开场秒过）。
  - **Day 11 P1（昨夜抢跑完成代码与原理）**：`03-api-and-ai-tests/pytest-scripts/framework/` 四层骨架（5 文件 / 7 用例）代码逻辑已完成，待 Day 12 开 Docker 在 PyCharm 实跑拿真绿灯。
- **当前薄弱点与关注项**：
  - **SQL**：概念与审题全面脱红，仅专盯 **纯手滑项**（表名 `models` 拼写 + `SELECT` 换行每列尾英文逗号 `,` + 末尾 `;`）；明日冲 `K3`/`K7`/`K10` 绿灯并解锁新梯度 **自连接 / 窗口函数 `ROW_NUMBER()`**；
  - **MySQL 索引**：明早 30 秒过一遍最左前缀 & 回表/`Using index` 2 句复验，并在 Navicat 真库实跑 `EXPLAIN`；
  - **工程实跑收口**：明早开 Docker 在 PyCharm 跑通 `framework/test_assets_core.py`（7 条用例）拿真绿灯。
- **被测系统状态**：Snipe-IT `v8.8.6`（`localhost:8000`）+ MariaDB `11.8.10`（宿主机端口 `13306`），当前未开 Docker；本机 Anaconda 已齐备 `requests`、`pymysql`、`pytest 7.4.4`。
- **Day 12 满配高密度入口（12/26，严格按 `PLAN.md` 实测耗时基线排足 3.5～4 小时，PyCharm 看代码）**：
  1. **P0（30m）**：SQL `1+2` 脱稿盲写（贴原始 SQL：冲 `K3`/`K7`/`K10` 转 `🟢` + 清零漏逗号/拼写 + 解锁新梯度 **自连接 / 窗口函数 `ROW_NUMBER()`**）；
  2. **P1（45～60m）**：开 Docker 在 PyCharm 实跑通 `framework/test_assets_core.py` 拿真绿灯（补测 `staff01` `403` 水平越权）→ 扩充至 12～15 条高价值用例并接入 HTML 报告 → 顺手沉淀 ≥2 个 `ai-review-corrections.md` 真实 AI 纠偏案例；
  3. **P2（40～50m）**：30 秒快验 MySQL 最左前缀/回表 + Navicat 真库实跑 `EXPLAIN` + 1 块高频面试场景测试设计（CSV 导入 / 支付 / 登录）+ 1 道 10～15 行基础 Python 笔试思维题。
