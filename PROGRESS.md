# QA 实习冲刺进度追踪（最新：Day 17 跨年夜单任务保底完成，Day 18 满 240m 攻坚抓包 + Linux 两大 S 级）

> 📌 **执行规则**：每天开场先按序读 [AI-RULES.md](AI-RULES.md)（含顶部《沟通与交互准则》）→ [PLAN.md](PLAN.md) → 本文件 → [sql-error-notebook.md](05-summary-and-interview/sql-error-notebook.md) → [review-cards.md](05-summary-and-interview/review-cards.md)。

- **今日完成（Day 17，12/31 周四，实测时段：23:24 启动 ～ 23:45 收尾，晚间时间受限只做 1 项保底）**：
  - **① 复习（仅完成题卡闭卷 12 张，SQL 跳过）**：
    - **12 张到期题卡闭卷（1 ✅ / 2 🟡 / 9 ❌）**：
      - **`D06` 正式晋级阶段 1（下次 `1/3`）**（全库第 3 张升阶段卡）；
      - **`D02`、`M05` 脱红翻 🟡（下次 `1/2`）**（边界值上点/离点/内点位置纠正，索引失效答出 4 核心场景）；
      - **9 张为 🔴（下次 `1/1`）**：`H01`（漏 302）、`H03`（502 混成超时 + 排查一刀切）、`D05`（空白）、`S09`（漏避坑方案）、`M01`（主键漏非空 + 没唯一键后果连续两天错）、`M06`（连续 4 次不背 `ALL`/`NULL`/`filesort` 判定线），以及 **Linux 核心 3 卡 `L01`～`L03` 全军覆没（0/3，查进程说成 `cl`、查端口说成 `ping`）**。
  - **②③④⑤**：今日全部顺延；按等级取舍在明日 **1/1（Day 18，正常 240m）** 保两大 S 级（抓包专项 + Linux 高频命令与 WSL 排查），B 级 Shell 脚本与 Docker 口述放入加餐队列。
  - **⑥ 收尾（完成）**：更新 `PROGRESS.md`、`review-cards.md`、`sql-error-notebook.md`、`troubleshooting-log.md`（无新学知识点，`daily-study-notes.md` 无需灌水），输出 9 张 🔴 卡朗读清单并推送 Git。
- **当前欠账（按 S 级 → A/B 级排序）**：
  1. **【最高优 · S 级 · 1/1 必清】Day 16 抓包专项（Fiddler + Chrome F12 深挖 + 断点改包素材）**；
  2. **【最高优 · S 级 · 1/1 必清】Day 17 Linux 高频 20 命令复训 + WSL 3 大排查场景实敲**（`L01`～`L03` 今晚 0/3，必须实敲重建肌肉记忆）；
  3. **【高优 · S 级】**SQL 字符串脱敏/拼接（冲 `C2` 转 🟢）+ Day 15 ⑤ HTTP 闭卷（GET vs POST + 接口设计 6 维/4 层断言）；
  4. **【B 级 / 加餐顺延】**Day 17 Shell 脚本（`health_check.sh`、`log_stat.sh`）与 Docker 1 分钟口述、Python「单词频率 Top3」、用例题「电梯」；
  5. **【历史小欠账】**清理 `DELETE http://localhost:8000/api/v1/categories/6`、Day 14 ⑤ pytest 补充八股/AI 纠偏口述、Day 12 ⑤ Navicat `EXPLAIN` 实跑。
- **当前薄弱点与高危警报**：
  - **🔴 Linux 命令彻底遗忘（`L01`～`L03` 0/3）**：查日志 `tail -f`/`grep`、查进程 `ps -ef`、查端口 `ss`/`netstat`/`lsof` 全部失忆甚至把 `ping` 当端口查看；明日必须在 WSL 里亲手敲完 3 个场景；
  - **🔴 顽固红卡钉子户**：`M06` 连续 4 天漏 `ALL`/`NULL`/`Using filesort` 判定线；`H03` 混淆 502（连不上/挂了）与 504（超时）；`M01` 连续两天答错没唯一键后果；`H01` 连漏 302；
  - **🟠 用例设计（4.7/10）与 Python 口述**：后续用例题统一用「12～15 行精炼清单体」冲 6+ 分；1/2 是用例专题日（限时 5 题）集中拉升。
- **被测系统状态**：Docker Desktop（Snipe-IT `v8.8.6` `localhost:8000` + MariaDB `11.8.10` `13306`）状态未变动；明日抓包实操前确认容器已启动；`categories` 表留有测试数据 `id=6` 待清理。
- **Day 18 入口（1/1 周五，元旦缓冲日正常满 240m — 保两大 S 级、挪 B 级）**：
  1. **① 复习（45m）**：
     - SQL 2 题（补字符串脱敏/拼接 + 综合查询，25m，冲 `C2` 连续 3 天正式转 🟢）；
     - 到期题卡闭卷 12 张（全部 **9 张 🔴 红卡** `H01`/`H03`/`D05`/`S09`/`M01`/`M06`/`L01`～`L03` + 3 张 S 级逾期 Linux 卡 `L04`～`L06`，20m）；
  2. **②③ 模块 A — Fiddler + Chrome F12 抓包专项（95m，S 级）**：
     - 原理速讲（20m）：代理/中间人机制、HTTPS 根证书原理、Fiddler 4 核心区与 5 能力、Charles 一句话对比；
     - 实操（75m，**装工具/证书排错硬上限 35m，超时直接切 Chrome F12 深挖 + 原理备选**）：抓本地 Snipe-IT + HTTPS、断点篡改参数验后端校验、AutoResponder、弱网、Composer 重放、F12 深挖；沉淀「Fiddler 改包验后端校验」素材；
  3. **②③ 模块 B — Linux 复训 + WSL 3 大排查场景实敲（60m，S 级）**：
     - 补高频参数（`grep -n/-v/-C/-i`、`awk`、`sort | uniq -c | sort -nr`、`ss -tunlp`、`df/du/free`）；
     - WSL 实敲 3 场景：① 统计日志 ERROR 数 + Top5 访问 IP；② “服务访问不了”全链路排查（进程 → 端口 → 本机 curl → 日志）；③ 磁盘满找大文件；
  4. **④ 精简日练（20m）**：用例题「电梯」（精炼清单体冲 6+ 分，为 1/2 用例专题日热身；或补 Python「单词频率 Top3」二选一）；
  5. **⑥ 收尾（20m）**：新增 Fiddler/F12 与 Linux 排查新卡 + 更新 5 件套 + 输出睡前 🔴 卡清单 + Git 推送。
