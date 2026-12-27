# QA 实习冲刺进度追踪（最新：Day 13 周测 #1 与 pytest 扩充完成，准备开启 Day 14 测试基础理论系统化）

> 📌 **执行规则**：每天开场先按序读 [AI-RULES.md](AI-RULES.md) → [PLAN.md](PLAN.md) → 本文件 → [sql-error-notebook.md](05-summary-and-interview/sql-error-notebook.md) → [review-cards.md](05-summary-and-interview/review-cards.md)。

- **今日完成（Day 13，12/27 周日，实测时段：12:15 启动 ～ 20:10 完成，含午间及下午分段休息）**：
  - **周测 #1（替换 ①，完成）**：
    - **笔试 3 / 3 全通 🎉**：全新面试通用表「学生-课程-成绩」SQL 2 题（多表 + 双条件 `HAVING`、`NOT IN` 反查未选数学）100% 跑通且 **`C1` 逗号零失误**；**`K6`、`S1` 正式升级 `🟢 已通关`**（累计通关跃升至 **15 项**！）；Python 成绩过滤题在微例题引导下 100% 独立写通；补充 `NOT IN` 子查询含 `NULL` 返空集的面试防坑点。
    - **口面 11 张题卡闭卷检验（0 ✅ / 2 🟡 / 9 ❌）**：`M04`（最左前缀）与 `P17`（fixture vs 全局变量）进步翻 🟡（下次 12/29）；`T02` 回归测试理解拧正、`M03` 记住 `Extra: Using index`、`M05` 想起 3 条失效场景；但 `T01`（仍误说“发布前介入”）、`M09`（把默认隔离级别串台成“原子隔离级别”）、`D01/D04/M08/P15` 仍需巩固。
    - **周日体感检查点（已落地微调至 `AI-RULES.md`）**：有效时长每天 3～4 小时匹配计划；① 讲概念不再强制硬绑 Snipe-IT 实操，讲完主动问是否需要举例/演示；② 工程代码坚持骨架填空/挑刺/讲原理；③ 每晚收尾末尾直接附「睡前 5 分钟 🔴 卡朗读清单」；④ 严禁 `<details>` 折叠标签，用例设计答案全展开并永久归档至 `02-test-cases/scene-design-answers.md`。
  - **②③ 合并（100m，高质量完成！）**：
    - 安装 `pytest-html 4.2.0` 并配置 [pytest.ini](03-api-and-ai-tests/pytest-scripts/framework/pytest.ini)（自动生成独立 HTML 报告 + 注册 `smoke`/`crud`/`auth`/`boundary`/`regression` 5 标签）；
    - 将框架从 7 条扩充至 **19 条用例**（[test_assets_core.py](03-api-and-ai-tests/pytest-scripts/framework/test_assets_core.py) 7 条 + [test_assets_extended.py](03-api-and-ai-tests/pytest-scripts/framework/test_assets_extended.py) 12 条，覆盖 CRUD + 软删查库、重复借出幂等与空闲归还、无/篡改 Token 401、水平/垂直越权 403、参数边界、BUG-001/002/003 回归）；
    - 用户在 PyCharm 独立完成骨架填空与 3 处埋坑审查（精准抓出假通过与 AI 瞎猜 `422`，纠偏 `@pytest.mark.xfail` vs `@pytest.fixture` 串台），全套实跑通过 **`17 passed, 2 xfailed in 2.07s`** 并生成 [report.html](03-api-and-ai-tests/pytest-scripts/framework/reports/report.html)；
    - 沉淀 **4 个真实 AI 纠偏案例**至 [ai-review-corrections.md](03-api-and-ai-tests/ai-review-corrections.md)。
  - **④ 日练（40m，完成）**：
    - **用例设计「搜索框」**：**2.0 / 10 分**（深度剖析“按控件拆 + 头尾 + 界易兼性安异”融合打法；主流程已放第 1 条、逻辑明显清晰，已将「登录功能」与「搜索框」完整 10 分答案展开并归档至 [scene-design-answers.md](02-test-cases/scene-design-answers.md)）；
    - **Python 手写题**：`dedup_keep_order`（`seen = set()` O(n) 保序去重）与 `most_frequent`（字典计数 + 打擂台）逻辑全对。
  - **⑥ 收尾（完成）**：新增 3 张新卡（`S09`、`P18`、`P19`），更新 5 件套、贴出睡前 5 分钟 🔴 卡朗读清单并推送 Git。
- **当前欠账（放入加餐队列优先补回）**：
  1. Navicat 真库实跑 `SHOW INDEX FROM assets;` + 3 条 `EXPLAIN` 实测，以及 3 条大表索引（覆盖索引 / `varchar` 漏引号 / 联合索引最左前缀）闭卷判断（Day 12 ⑤）；
  2. 确认能 30 秒口述 `dedup_keep_order` 用 `seen = set()` 降复杂度至 `O(n)` 的原因。
- **当前薄弱点与关注项**：
  - **🔴 概念与专业术语保持率（头号重点）**：笔试写 SQL/Python 很稳，但纯口述概念易忘或串台（`T01` 介入时机、`M09` 隔离级别名、`P15` `xfail` vs `fixture`）；靠**每晚 5 分钟红卡朗读** + **明日 Day 14 测试基础理论专题**集中攻坚；
  - **🔴 用例设计 10 分结构习惯（S 级）**：已理解“头 + 控件拆法 + 界易兼性安异 + 尾”，明天「水杯」实战把 6 个非功能维度和澄清需求真正用出来，目标冲 6+ 分；
  - **🟡 SQL 仅余收口观察**：`C1`/`C2` 已首日脱红转黄（注意句尾分号 `;`），`K4`/`K11` 差 1 天转绿，继续用新表/新梯度推进（下步解锁窗口函数分组 Top-N 与 DML/DDL）。
- **被测系统状态**：Docker Desktop 已启动，Snipe-IT `v8.8.6`（`localhost:8000`）+ MariaDB `11.8.10`（宿主机端口 `13306`）运行正常；`framework/` 全套 **19 条用例实跑 `17 passed, 2 xfailed in 2.07s`**，HTML 报告已生成。
- **Day 14 入口（12/28 周一，测试基础理论系统化（S 级核心），总计 240 分钟；详见 PLAN.md Day 14）**：
  1. **① 复习（45m）**：
     - SQL 新表/新梯度 2 题（告别老模板，推进 **「用户-订单」表 + 窗口函数 `ROW_NUMBER()` 分组 Top-N（先给 3 行微语法卡）或 `CASE WHEN` + 标量子查询冲 `K4`/`K11` 绿灯**）；
     - 到期题卡闭卷 12 张（按优先级 `🔴 → S 级 → 逾期最长` 抽取 12 张，检验今晚 5 分钟睡前朗读成效！）；
  2. **②③ 合并（110m，测试基础理论系统化 · S 级，每块讲完 ≤8m 立即口述并询问是否需要举例）**：
     - 测试分类全景（阶段/黑白灰盒/静动态/质量特性/手自动/冒烟回归 αβ 探索性）；
     - 开发模型与测试（瀑布、V 模型、W 模型、敏捷迭代测试怎么干）；
     - 用例 8 要素与用例评审；
     - Bug 要素、生命周期、**严重程度 vs 优先级（四象限举例）**、开发不认 Bug / 偶现 Bug 怎么处理；
     - 测试计划、测试报告、准入准出、停止测试标准；
     - **项目映射**：把 Snipe-IT 真实做过的事逐一对应到上述专业分类；
  3. **④ 日练（40m）**：用例题「水杯」（非软件经典题，冲 6+ 分，批改后纯 Markdown 展开并归档至 `scene-design-answers.md`）+ Python「判断回文 + 两数之和（字典解法）」（先给微例题/语法积木再手写）；
  4. **⑤ 昨日复现（25m）**：闭卷复测 pytest 补充八股（`-m`/`-k`、`skip`/`xfail`、接口关联）+ 面试官口吻口述 1 个你亲手抓出的 **AI 代码纠偏案例**（L1/L2）；
  5. **⑥ 收尾（20m）**：出新卡 + 更新 5 件套 + 附睡前 5 分钟 🔴 卡朗读清单 + Git 推送。
