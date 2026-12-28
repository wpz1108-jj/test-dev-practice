# 每日排错与成长日志（Troubleshooting Log）

> **使用规则**：每天学习与项目实操结束前，花 15 分钟记录今天遇到的真实报错、卡点、排查步骤与解决思路。这既是你的技术排错资产，也是未来技术面试与国企/考公面试的“真实实务素材库”。

---

## 记录模板（每日复制追加）

### Day X（YYYY-MM-DD）
- **今日进度**：
  - 基础任务：
  - 项目任务：
- **遇到的报错 / 卡点现象**：
  - 
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 
- **根本原因与解决方案**：
  - 
- **今日收获 / 避坑总结（1~2 句话）**：
  - 

---

### Day 0（2026-12-15）
- **今日进度**：完成 4 周总控计划确认、初始化 `QA-Portfolio-4Weeks` 作品集目录骨架、选定被测开源项目为 **Snipe-IT（`grokability/snipe-it`）**。
- **环境就绪状态**：本机 Docker Desktop 与 Git 已安装就绪；计划 Day 1 下午使用 `Docker Compose` 部署 Snipe-IT + MariaDB（并映射数据库端口方便后续直连查库）。

### Day 1（2026-12-15）
- **今日进度**：
  - **基础任务**：掌握软件测试 7 步标准流程、等价类划分与边界值分析；完成 MySQL 单表查询 10 题并全部订正通过；晚间针对 `GROUP BY` / `ORDER BY`、`WHERE` / `HAVING`、`COUNT(*)` / `COUNT(列名)` 与 `AS` 别名进行模拟表例题拆解及 5 道综合加练。
  - **项目任务**：在 Windows 11 + Docker Desktop (WSL2) 上通过 Docker Compose 一键跑通 Snipe-IT v8.8.6 + MariaDB 11.8.10，完成初始化、Navicat 连库配置与 `test-plan.md` 环境登记。
- **遇到的报错 / 卡点现象**：
  - **SQL 基础与拼写错误**：把字段名/筛选值误写在 `FROM` 后、列名与 `*` 同写、`IN` 内误用 `or`、误输中文逗号 `，`；列名误加单引号（如 `'status_id'`）、判空误写 `!= null`；出现关键词拼写失误（`selsect` / `cout` / `ESC` / `limt`）及漏写 `LIMIT`。
  - **SQL 聚合与分组逻辑卡点**：混淆两个 `BY` 及 `WHERE` / `HAVING` 的过滤时机；`COUNT(name)` 误代 `COUNT(可空列)`；受中文语序影响在分组统计题中误写 `SELECT *`，并把 `COUNT(...) AS 别名` 错放进 `HAVING` / `ORDER BY`；用 `GROUP BY` 时 `SELECT` 漏选分组列；同时统计总数与已领用数时误加 `WHERE` 导致总数丢失。
  - **审题与边界细节失误**：用例设计初版漏了右边界（100000）、无效离点（0 / 100001）及“非整数”约束；SQL 审题时误用 `status_id` 代 `assigned_to` 判断领用、“大于”误带等号、“排除”条件写反（`!=` 误写为 `=`）。
  - **环境认知卡点**：初次连库时容易混淆本地客户端（Navicat）与容器内数据库实例及映射端口（`3307:3306`）。
- **排查过程**：
  - 逐条对照 SQL 7 步书写顺序（`SELECT` → `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `ORDER BY` → `LIMIT`）排查并重写；借助 5–6 行模拟资产表逐行推演“原始行 → 过滤 → 分组压扁 → 再过滤 → 排序”的数据变化，定位理解偏差。
  - 对照需求关键词（“整数”“含边界”“大于”“排除”）逐项补齐测试用例与 SQL 条件；核对 `docker-compose.yml` 端口映射与 `.env` 凭据完成 Navicat 连库验证。
- **根本原因与解决方案**：
  - **根因**：零基础初期对 SQL 骨架及数据库“客户端-服务端”架构不熟；更核心的是**中文需求描述顺序（先圈范围、再分组、最后统计）与 SQL 书写顺序（首行先声明最终结果列）相反**，且未建立“分组会把多行压扁、明细列随之失效”的直觉。
  - **解决方案**：
    - 写复杂查询改用**“先空着 `SELECT`，顺着写完 `FROM` / `WHERE` / `GROUP BY` 后再回头填最终报表列”**的流程。
    - 固化防错铁律：表名永远跟 `FROM`、`AS` 别名只归 `SELECT` 管、按谁分组 `SELECT` 就带上谁、列名裸奔文字才加单引号、数全表用 `COUNT(*)` 统计非空才用 `COUNT(可空列)`、判空一律用 `IS NULL` / `IS NOT NULL`、全英文半角符号。
    - 理清容器端口映射链路（宿主机 `3307` → 容器 `3306`）。
- **今日收获 / 避坑总结**：
  - 写用例和写 SQL 都要像抓关键字一样抠死“整数 / 含边界 / 必填 / 排除 / 具体字段名”等需求约束。
  - `SELECT` 对应的不是题目第一句话，而是**最终要端出来的报表表头**；只要出现 `GROUP BY`，就绝不能写 `SELECT *`。
  - 本地跑通并直连真实的 Snipe-IT 数据库，是后续验证业务操作是否准确落库的关键底座。

### Day 2（2026-12-16）
- **今日进度**：
  - **基础任务**：完成单表聚合盲测热身；掌握判定表法与场景法；学习并练习 MySQL 多表联查（`INNER JOIN`、`LEFT JOIN`、`LEFT JOIN + IS NULL` 反查、三表联查、标量与列表子查询）。
  - **项目任务**：验证 Snipe-IT 状态拦截规则（`deployable=1`）、员工名下有未归还资产时禁用（放行）vs 删除（强拦截）的落库差异、无痕窗口隔离 Cookie 实测 URL 垂直越权拦截；完成 `test-plan.md` 与 `business-mindmap.md` 初版。
- **遇到的报错 / 卡点现象**：
  - **环境部署深度排错（补记）**：① 旧版 Docker Desktop 4.20.1 与当前 WSL2 内核不兼容叠加 Windows 未完成更新重启，导致 Docker 引擎无法启动；② MariaDB 直接挂载 Windows 本地文件夹时因文件系统大小写不敏感，初始化建表失败导致 Snipe-IT 页面报 500。
  - **权限测试“假越权”干扰**：在同一 Chrome 浏览器中同时登录管理员与普通员工，输入管理员 URL 时看似能访问，一度怀疑出现越权 Bug。
  - **多表 SQL 手写失误**：出现 `LEFT INNER JOIN` 混写、三表联查重复写 `FROM` 表名、多表同名 `id` 漏加表别名、左连接统计每人数误用 `COUNT(*)` 及混入中文逗号/括号。
- **排查过程**：
  - 排查 Windows 更新与 WSL2 版本并升级 Docker Desktop，将虚拟磁盘迁至 D 盘；排查 500 报错定位至 MariaDB Windows 挂载目录大小写问题，改用 Docker 命名卷 `db_data` 重建验证通过。
  - 怀疑同浏览器 Session Cookie 共享干扰，使用 `Ctrl+Shift+N` 打开 Chrome 无痕窗口单独登录 `staff01` 再次直连 `/hardware/create` 与 `/users`，确认后端返回无权限拦截。
- **根本原因与解决方案**：
  - **根因**：Windows NTFS 默认不区分大小写与 Linux 下 MariaDB 表名大小写敏感规则冲突；同源浏览器多标签页共享同一份 Session Cookie；多表 SQL 语法肌肉记忆尚不牢固。
  - **解决方案**：数据库持久化统一使用 Docker 命名卷；多角色权限测试一律使用无痕窗口或不同浏览器（后续用不同 Token）做会话隔离；固化多表 SQL 规则（`INNER`/`LEFT` 二选一、多表字段全加别名、左连接计数用 `COUNT(右表.id)`、文字才加英文单引号）。
- **今日收获 / 避坑总结**：
  - 发现疑似 Bug 时先排除测试环境与操作干扰（如浏览器 Cookie 串号），确认可稳定复现后再定性，避免误报。
  - 前端置灰拦截（如 `Pending` 不可借、有资产员工不可删）不等于后端绝对安全，后续接口测试需重点验证绕过前端直调 API 的后端校验一致性。

### Day 3（2026-12-17）
- **今日进度**：
  - **基础任务**：完成 HTTP 状态码（`401`/`403`、`500`/`502`/`504`）与数据库主键/唯一键/外键场景辨析；在 `snipeit_app` Docker 容器终端完成 Linux 第 1、2 组 11 个高频命令实敲（`ps`/`kill`/`cd`/`ls`/`cat`/`tail`/`grep`/`wc`/`du`/`echo`/`find`）；晚间完成 3 道脱稿 SQL 盲写加练并沉淀 10 条 SQL 核心排错法则。
  - **项目任务**：完成 Snipe-IT 唯一键/空格去重、金额完整边界（`-100` / 14 位多币种 By Design / 20 个 `9` 卡在 `DECIMAL(20,2)` 无 500 溢出）、XSS 纯文本转义、双标签页并发抢占借出（F12 + 查库 + `laravel.log` 三证合一）实测；在 Navicat 对真实 `snipeit` 库跑通 3 条多表联查与聚合核验 SQL；定稿 12/18～1/8 22 天冲刺终版 `PLAN.md`。
- **遇到的报错 / 卡点现象与融合总结**：
  - **概念与 Linux 小失误**：HTTP 无权限误记为 `402`（应为 `403`）；对“数据库未建唯一键”的后果判断反了（无唯一键不会报 500，而是静默写入重复脏数据）；Linux 终端敲出 `ls-a`/`ls-la` 漏空格报 `command not found`。
  - **SQL 实操与脱稿盲写 10 大卡点融合复盘**：
    1. **看不懂表关系（`ON` 不知连什么）**：Navicat「外键」页签为空（Snipe-IT 用代码维护逻辑外键，未建物理外键）→ 去「设计表 → 索引」找 `*_id`（如 `model_id`、`status_id`）和 `assigned_to` 连对方表 `id`（切忌拿 `assets.id` 误连 `models.id`）。
    2. **Navicat 表太宽不好对照**：单条看切右下角「表单视图」，查库核对直接用「查询编辑器」只 `SELECT` 目标列。
    3. **拼写与基础标点失误**：`form`（`FROM`）、`ona.assigned_to`（漏空格）、`ssets`/`asset.`（漏字母）、`moders`（`models`）、`b.usersname`/`b.name`（实为 `username`），以及 **`SELECT` 最后一个字段末尾多打逗号**（如 `purchase_cost, from`）。
    4. **别名与原表名叠加/混用（报 `1054`）**：禁止 `a.assets.deleted_at` 或起了别名后在 `WHERE` 混写原表名；整条 SQL 必须统一。
    5. **`LEFT JOIN` 主表与多表结构错误（报 `1052`）**：保留所有资产时左主表必须放 `FROM assets`；每连一张表必须完整写一遍 `LEFT JOIN ... ON ...`；`ON` 字段必须带表前缀防止 `id` 歧义；多表同名列用 `AS` 区分表头（如 `assets.name AS asset_name`）。
    6. **何时用 `LEFT JOIN` vs `INNER JOIN`，以及 `AND` 放 `ON` 还是 `WHERE`（🔥 面试核心）**：
       - 左表未匹配数据要保留（“所有/全部/即使……也保留/含未……”）→ `LEFT JOIN`；反查缺失（“没有……/未……”）→ `LEFT JOIN ... WHERE 右表.id IS NULL`；只看已匹配交集 → `INNER JOIN`。
       - **右表过滤条件必须写进 `ON ... AND 右表条件`**（如 `ON users.id = assets.assigned_to AND assets.deleted_at IS NULL`）：若误放进 `WHERE`，会把右表补成 `NULL` 的左表记录整行筛掉，导致 `LEFT JOIN` 退化成 `INNER JOIN`（反查缺失 `WHERE 右表.id IS NULL` 除外）；同时注意 1 对多连接会产生行数膨胀。
    7. **`AVG()` 分母与 `NULL` 陷阱**：`AVG(purchase_cost)` 默认直接跳过 `NULL`（不当 0 也不计入分母）；若业务要求空值按 `0` 摊入总数，须改写为 `AVG(IFNULL(purchase_cost, 0))`。
    8. **SQL 逻辑执行顺序（非“从右往左”）**：`FROM / JOIN ... ON` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`。因此 `WHERE` 不能用 `SELECT` 的 `AS` 别名，而 `ORDER BY` 可以；平时写 SQL 顺着此逻辑顺序敲最不易乱。
    9. **子查询与单层 `WHERE` 规范**：同一层查询**只能有一个 `WHERE`**，多条件用 `AND` 连接（不可连写两个 `WHERE`）；无 `GROUP BY` 时不写 `HAVING` 或多余的 `COUNT()`；标量子查询筛选软删除时，**子查询内层与主查询外层均需加 `deleted_at IS NULL`**，别漏 `LIMIT`。
    10. **分组遗漏**：题干出现“统计每个员工/每个分类”时，有聚合函数必配 `GROUP BY`（如 `GROUP BY users.id, users.username`）。
- **排查过程**：
  - 在 Navicat 中结合「设计表 → 索引」与 `1052`/`1054` 报错逐条修正 3 道真库多表 SQL 并全部跑通；晚间通过 3 道脱稿盲写题暴露并逐项复盘 `ON` 条件位置、末尾逗号、单层 `WHERE` 与子查询内外层软删除过滤问题。
  - 在资产编辑页用 20 个 `9` 测试 `purchase_cost` 极限值，结合 F12 Network 观察 `302` 提示确认后端精确校验 `DECIMAL(20,2)` 上限；从国际化多币种业务视角修正认知（14 位大额属 By Design，非漏洞）。
- **根本原因与解决方案**：
  - 逻辑外键需通过索引与 `*_id` 命名规律定位；SQL 手写不熟集中在脱离自动补全后的标点/拼写、关联键错配及 `LEFT JOIN` 执行时机混淆，已纳入每日 30 分钟脱稿盲写专项清零。
- **今日收获 / 避坑总结**：
  - 边界测试既要结合数据库字段类型（`DECIMAL(20,2)`），也要具备国际化业务视野（避免把多币种大面额误报成缺陷）；
  - “F12 + 查库 + `laravel.log`”三证合一验证双标签页并发借出零误报；吃透 **`LEFT JOIN` 的 `ON` vs `WHERE`**、**`AVG` 跳 `NULL`** 与 **SQL 逻辑执行顺序**，直接覆盖了面试高频 SQL 核心考点。

### Day 4（2026-12-18）
- **今日进度**：
  - **基础任务**：完成 3 道 SQL 脱稿盲写与 Navicat 真库订正；完成 Python 第 1 课 2 道 JSON/字典/列表实操小题；在 WSL 终端实敲通过 Linux 后 2 组 9 个命令（网络排查 + 资源权限打包）。
  - **项目任务**：调整用例工程模式为“人控高风险实测 + AI 格式化落盘”，生成首批 25 条高密度核心用例（`core-test-cases.csv`），并完成 7 项高风险挖雷实测（含水平/垂直越权 F12 `403`、`Pending` 资产 URL 强借 `302` 拦截、软删除资产编号复用与 `Restore` 冲突拦截、在借资产禁删、未来日期静默落库、`12.345` 小数四舍五入）。
- **遇到的报错 / 卡点现象**：
  - **SQL 脱稿 0/3 一次通过**：① 3 题全部把“未软删除”写反成 `deleted_at IS NOT NULL`；② 写 `COUNT(...)` + 普通列时缺乏写 `GROUP BY` 的条件反射意识，且第 2 题误写 `GROUP BY models`（表名）；③ 题 1 仍将 `assets.deleted_at` 放进 `WHERE` 导致 `LEFT JOIN` 退化，且 `COUNT` 误选 `department_id`；④ 题 2 `ON` 仍误连 `assets.id = models.id`；⑤ 题 3 子查询漏写 `NULL` 成残缺语法 `is not`。
  - **测试执行混淆**：首轮测试越权时把 `/hardware/create`（垂直越权）当成水平越权，后补测 `/hardware/1` 与 `/hardware/1/edit`（`403`）才真正覆盖水平越权。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 结合 `sql-error-notebook.md` 逐题定位根因并补充“无 `GROUP BY` 意识”与“软删除语义写反”标签，在 Navicat 真库跑通修正后的 3 条 SQL。
  - 在 Snipe-IT 结合 Chrome F12 Network 状态码（`403` / `302`）与 Navicat 查 `assets` 表（`id=5` vs `id=7` 的 `deleted_at`、`assigned_to`、`purchase_date`、`purchase_cost`）完成三方核验。
- **根本原因与解决方案**：
  - 软删除 `deleted_at` 存的是“删除时间戳”，因此**未删除 = `IS NULL`**；写任何聚合查询前先强制自问“是否有每个/各，或 `SELECT` 同时有普通列与聚合函数”以触发 `GROUP BY`。
  - 明确区分垂直越权（低权限访问高权限菜单/功能）与水平越权（同级/低权限篡改 ID 访问他人数据）。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 软删除允许复用 `asset_tag` 后，必须追测 `Restore` 恢复旧记录的唯一性冲突——本轮实测证实 Snipe-IT 做了 `302` 友好拦截，不会触发 500 或双活重名。
  - 把精力集中在状态机绕过、越权与数据一致性等高风险实测，由 AI 整理标准化 CSV，效率与质量显著优于手敲重复 CRUD 用例。

### Day 5（2026-12-19）
- **今日进度**：
  - **基础任务**：完成 3 道 SQL 脱稿盲写（Navicat 真库订正跑通）；完成 Python 第 2 课（函数封装与 `try/except` 异常捕获）6 组用例全通过；同步升级 `PLAN.md` 为高强度去水分实战版并固化 3 条【执行留意项 & 体感检查点】。
  - **项目任务**：将 `core-test-cases.csv` 扩充至 **52 条**（7 大风险域完整衔接 Phase 1～3），完成 Phase 1 最后 4 个纯 Web 高风险挖雷点实测（`TC-026`、`TC-027`、`TC-029`、`TC-034`）。
- **遇到的报错 / 卡点现象**：
  - **SQL 脱稿暴露新盲区（0/3）**：① 列表子查询外层仅 `FROM assets` 却写 `WHERE status_labels.name IN (...)`（报 `1054`），且子查询内写出 `WHERE name = 'Ready to Deploy' or 'Pending '` 逻辑布尔陷阱与尾部空格；② 题 1 仍错用 `INNER JOIN`、把 `assets.deleted_at IS NULL` 放进 `WHERE`、漏写 `GROUP BY`、`ON` 错连 `assets.purchase_cost`、中文别名误套单引号；③ 题 2 求总金额误用 `COUNT`、“大于等于 2”误写 `> 2`、`ON` 错连 `assets.id = status_labels.id`。
  - **Snipe-IT 挖出 2 个真实缺陷候选**：
    1. **`CANDIDATE-01`（`TC-029` 状态机矛盾）**：编辑在借资产 `id=7`（`assigned_to=3`）硬改状态为 `Pending`（`status_id=1, deployable=0`）直接保存成功且未清空借出人，编辑页下方仍错误显示绿字 `This asset can be checked out.`，DB 出现不可部署却仍在借的矛盾状态。
    2. **`CANDIDATE-02`（`TC-034` `LIKE` 通配符未转义）**：搜索框输入 `%`、`_`、`'`、`\` 均返回 `200` 无 `500`（参数化防注入正常），但输入单个 `%` 或 `_` 返回 `13.6 kB` 全表资产，与空搜索一致，实锤后端未转义 `LIKE` 通配符。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 结合 Chrome F12 Network 响应状态码（`302` / `200`）与响应包体大小对比（空搜索 `13.6 kB` vs `%`/`_` `13.6 kB` vs `\` `1.3 kB` vs `'` `3.3 kB`），同步在 Navicat 查 `assets`、`status_labels`、`models` 表字段完成三方实证。
- **根本原因与解决方案**：
  - SQL 错因已全部沉淀入 `sql-error-notebook.md`（新增 `K10`、回调 `K7` 红灯、强化 `S1`/`S5`），锁定为 Day 6 必考项；`K8`/`C1` 已连续 2 天零失误。
  - 对 `TC-026`（向 `activated=0` 禁用员工借出成功）做业务合理性核验：确认 Snipe-IT 中 `activated=0` 仅代表无后台登录权限（兼容非登录员工领用属 By Design），避免误报垃圾 Issue，归类为企业内控风控建议。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 区分“用例设计沉淀（52 条总库）”与“分阶段实测执行”后，Phase 1 既保质收官又挖出 2 个极具含金量的真缺陷候选（状态机矛盾 + `LIKE` 通配符未转义）。
  - 测特殊字符搜索时，不仅要看报不报 `500`，更要对比空搜索与 `%`/`_` 的响应包体大小，才能揪出静默漏出全表的通配符转义漏洞。

### Day 6～Day 7（2026-12-20 ～ 2026-12-21）
- **今日进度**：
  - **基础任务**：完成 Day 6、Day 7 共 6 道 SQL 脱稿盲写（Day 6 `K8`/`C1` 连续 3 天零失误转 `🟢`；Day 7 首次实现 **1/3 一次全对**）；完成 Python `requests` 3 场景接口断言跑通；整理 Cookie/Session/Token/JWT 随堂八股速查表。
  - **项目任务**：完成 Snipe-IT Personal Access Token 申请、Postman `401`/`403` 鉴权越权实测、5 大绕过前端置灰核心 API 靶点实测与查库核验（落盘 `boundary-and-auth-checklist.md`）；完成 Postman 环境变量脱敏模板与 **Newman CLI 跑批（5 请求 / 10 断言 / 0 失败，`670ms`）**并归档至 `03-api-and-ai-tests/postman/`。
- **遇到的报错 / 卡点现象**：
  - **Snipe-IT API 3 类报错结构不统一**：① 无 Token/伪造 Token 返回 `401`，但响应体是本地化 `{"error": "未授权或无访问权限。"}` 而非 Laravel 默认 `{"message": "Unauthenticated."}`；② 普通员工越权返回标准 `403` + `{"message": "This action is unauthorized."}`；③ 靶点 1/2/4 业务校验拦截全部返回 **HTTP `200 OK` 假象** + `{"status": "error", "messages": ...}`（且靶点 1 `messages` 为对象 `assigned_assets` 数组，靶点 2/4 为字符串）。
  - **Token 手改还原短暂误报 `401` & 导出文件误覆盖**：Postman 手改还原 Token 时因隐藏/易混字符短暂 `401`（重新完整粘贴恢复）；导出集合时误把 JSON 存进了 `postman/README.md`（收尾已重写修正）。
  - **靶点 3 正反向校验不对称 & 20 年期 Token 风控**：`DELETE /api/v1/hardware/3` 直接放行软删除在借资产（虽自动清空 `assigned_to` 并记 `checkin from` + `delete` 双日志，但与靶点 1 强拦删员工不对称，且 `status_id` 仍停在 `2`）；普通员工 `staff01` 默认可登录 `/account/api` 自签 **20 年有效期**个人令牌。
  - **Day 7 体感负荷与 Python 断层暴露**：Day 7 累计耗时约 4 小时负荷偏重；Python `requests` 实敲因不熟 `dict`/`list` 与 HTTP 请求对象，白纸盲写跨度过大导致仅看懂 60%～70%（场景 2/3 由 AI 一键生成）。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 每次发写/删 API 前后均在 Navicat 查 `assets`/`users`/`models`/`status_labels` 对比 `deleted_at`、`assigned_to`、`status_id` 变化，并核对后台操作日志与 `GET /api/v1/hardware` 总数（`6→5`）。
  - 用 `newman run ... -e ... --env-var "admin_token=..."` 验证脱敏模板零密钥泄露且 10/10 断言全过。
- **根本原因与解决方案**：
  - 针对 Snipe-IT 3 类响应差异，在 `boundary-and-auth-checklist.md` 与 Newman 脚本中分层断言（绝不只看 HTTP `200`）；Postman 敏感变量统一用 `Initial Value` 留空 + `--env-var` 动态注入。
  - 针对 Python 60%～70% 理解断层，从 Day 8 起切换为**“三步爬坡法”（带注释骨架 → 人工填空/照样改写 → 口述复盘）**，并把原 Day 7 的 `laravel.log` 解析与源码白盒顺延至 Day 8，避免重脑力撞车。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 接口自动化测试绝不能只断言 HTTP `200`，必须按真实业务协议拆解 `status`/`messages` 并结合数据库与操作日志交叉验证。
  - 借用 AI 写 Postman JS 断言脚本并盯紧业务校验逻辑是高效工程做法，但核心 Python `dict` 与 `requests` 必须靠“填空/照改”补足到 90%+ 理解度，不能被“看懂 AI 代码”的错觉带进 `pytest` 阶段。

### Day 8（2026-12-22 ～ 2026-12-23 午间补完）
- **今日进度**：
  - **基础任务**：完成 Day 8 SQL 脱稿 3 题（`K2`/`S3`/`C5` 连续 3 天零失误转 `🟢`，基础三题型收官，书写速度大幅提升）；独立补全并跑通 20～25 行 Python 日志解析脚本 `day8_log_analyzer.py`（`total=6`、Top 1 `3次`、`exit code 0`）；完成前后端 Bug 定界全链路随堂八股检验。
  - **项目任务**：完成 F12 `Offline` 断网恢复、弱网连点与 Postman 借出重放幂等实测；执行 7 行畸形 CSV 批量导入与导出公式注入验证，挖出 `CSV-01`～`CSV-04` 四项真问题；完成首次 30 分钟限时 Laravel 白盒源码核验（`AssetsController.php` L488～501）。
- **遇到的报错 / 卡点现象**：
  - **SQL 两处细节**：① `count (assets.id)` 在函数名与 `(` 之间多敲空格（MySQL 默认未开 `IGNORE_SPACE` 会直接报错）；② `status_labels.name is ('Ready to Deploy', 'Archived')` 误将列表匹配运算符 `IN` 写成 `IS`。
  - **Python 目录嵌套与概念表述小偏差**：PyCharm 将脚本建在了嵌套的 `pythonProject/` 子目录且硬编码了绝对路径（收尾已规范迁移至 `03-api-and-ai-tests/pytest-scripts/day8_log_analyzer.py` 并改相对路径）；口述 `dict.get(msg, 0)` 时准确指出会报 `KeyError`，但表述上把 `msg`（`key`）与次数（`value`）说混，已及时纠偏。
  - **CSV 导入实测踩出 4 项真缺陷/问题**：`CSV-01` 非数字成本 `abc` 零报错被静默置空 `NULL` 入库（`id=12`）；`CSV-02` 导入接口 `POST /api/v1/imports/process/1` 在有校验失败行时返回 **`500 Internal Server Error`**；`CSV-03` 报错表 `#errors-table` 未对超长无空格文本换行导致第 0 列撑宽至 **`2758px`** 溢出屏幕，且缺行号/`asset_tag`；`CSV-04` 导出 CSV 末尾混入底部合计行。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 结合 Chrome F12 Network（抓到 `ERR_INTERNET_DISCONNECTED`、单次 `302` 防连点、导入接口 `500`）、Navicat 查 `assets` / `action_logs`（核实 `id=9～13` 落库与 `purchase_cost=NULL`）及纯文本查看导出 CSV（确认 `'=1+1` 已中和转义）。
  - 使用 `docker exec snipeit_app sed -n '480,508p' /var/www/html/app/Http/Controllers/Assets/AssetsController.php` 定位 `CANDIDATE-01` 后端源码逻辑。
- **根本原因与解决方案**：
  - **白盒证伪 `CANDIDATE-01`**：`AssetsController.php` 第 `488～501` 行仅在目标状态既非 `pending` 也非 `deployable` 时才清空 `assigned_to` 并自动归还，且第 `489` 行注释明写 `// Pending is allowed here`（支持待维修/待归还期间保留持有人追踪）。据此将其改定性为 **By Design**，避免了向开源社区提交垃圾 Issue。
  - Day 9 缺陷报告聚焦真正站得住脚的 `CSV-01`、`CSV-02`、`CANDIDATE-02`、`CSV-03`。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 30 分钟轻度白盒源码核验直接帮我们避开了一个“黑盒看似像状态机 Bug、实为业务 By Design”的误报坑，这比盲目凑 Bug 数量更有工程含金量。
  - 批量导入器极易与单条表单校验脱节：测 CSV 必须覆盖“非数字文本金额”“超长无空格字符串”“公式注入 `=1+1`”并同步检查接口状态码与原始导出文本。

### Day 9（2026-12-23）
- **今日进度**：
  - **基础任务**：完成 SQL `1+2` 进阶换挡首日 3 题（`CASE WHEN` + 三表联查 + 冷门混搭抽查）及自主批改；独立补全并跑通 20～25 行 `pymysql` 直连查库脚本 `day9_db_check.py`；完成“接口幂等性、防重放与弱网测试点”随堂八股与订单支付防重口述检验；完成 `SnipeClient` 面向对象封装预习（实敲留至 Day 10）。
  - **项目任务**：完成核心缺陷 GitHub Issues 查重与深度白盒源码定界（`SnipeModel.php`、`Helper.php`、`ImportController.php`）；亲手撰写标杆缺陷报告 `BUG-001`，并完成 `BUG-002`～`BUG-004` 与 `OBS-001` 全部 5 份报告落盘至 `04-bug-reports/`。
- **遇到的报错 / 卡点现象**：
  - **环境端口与缺包**：核查本机运行容器发现 MariaDB 映射端口为 **`13306`**（而非早期记录的 `3307`），且 Anaconda Python 未预装 `pymysql`（报 `ModuleNotFoundError`）。
  - **SQL 新梯度首日错点**：首次写 `CASE WHEN` 写出残缺 `sum(THEN 1)` 并放错到 `GROUP BY` 下方、错用 `HAVING >= 5000` 代替行级条件聚合、`LEFT JOIN` 回潮写 `COUNT(*)`、标量子查询漏 `IFNULL`、出现 `is in` 语法错与 `usrsname` 拼写错。
  - **口述八股沟通与细节漏洞**：反驳开发“前端置灰防重复支付”时措辞偏冲，且漏掉“弱网自动重试”和“多标签页/多端同时点击”两个非恶意高频触发场景，查库未具体到流水/余额/状态三项。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 用 `docker ps` 确认宿主机数据库端口为 `13306`，补装 `pymysql` 后运行 `day9_db_check.py`（通过环境变量注密、`DictCursor` + `%s` 参数化查询），直接断言拿到 `id=12` `purchase_cost: None`。
  - 进容器深查 `SnipeModel.php`（L70～84）+ `Helper.php`（L760～773）确认 `CSV-01` 完整根因链；横向检索 `ImportController.php` 全部 3 处 `500` 分支（L256 / L307 / L424）逐一甄别合理性。
- **根本原因与解决方案**：
  - **`CSV-01` 完整根因**：`"abc"` 不满足 `is_numeric()`，进入 `Helper::ParseCurrency()` 执行 `floatval("abc")` 返回 `0.0`，随即命中 `SnipeModel.php` L80 `if ($value == 0)` 在模型校验前被静默置为 `null`，绕过 `nullable|numeric` 直接入库（而 `"-100"` 满足 `is_numeric()` 得以保留触发拦截）。
  - **`CSV-02` 横向定界**：`ImportController.php` L424 校验失败硬编码返回 `500`（应改 `422`/`400`，改前需核对前端报错表渲染是否依赖 `500` 回调）；同文件 L256 存储写入失败返 `500` 合理，L307 缺文件/非本人调用合并分支宜改 `404`（既纠 `5xx` 又保留防枚举存在性意图）。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 遇到接口 `500` 不急着当后端崩溃提单，查库证伪崩溃 + 查源码横向排查同文件其余 `500` 分支 + 提醒改前核对前端兼容，才能写出经得起研发和面试官追问的高含金量缺陷单。
  - 测防重复支付/幂等性时，不能只提“绕过前端用 Postman 刷接口”，结合“弱网自动重试”和“多标签页同时提交”两个真实用户场景，以及“流水/余额/状态 + DB 唯一约束/乐观锁”兜底，说服力强得多。

### Day 10（2026-12-24，Phase 2 收官 + 体感检查点）
- **今日进度**：
  - **基础任务**：完成 Day 10 SQL `1+2` 脱稿 3 题与自主批改；彻底听懂 `pymysql` vs `requests`、`requests.Session()`、`.json()` + `isinstance` 及 `pytest` / `@pytest.fixture` 的大局地图与核心原理；在“1 示范 + 1 照改”模式下正确补全 `test_day10_warmup.py` 的 5 行用例逻辑（本机已核实预装 `pytest 7.4.4`，待 Day 11 实跑）。
  - **项目任务**：完成 Phase 2 整体封箱复盘与 **Day 10 体感检查点**校准，将升级后的 **A/B 分层高效代码学习铁律**正式写入 `PLAN.md`；剩余 1 项 `staff01` API 水平越权并入 Day 11 `pytest` 用例直接自动测。
- **遇到的报错 / 卡点现象**：
  - **Python 学习方式受挫与卡点暴露**：在尚未完全建立“各脚本分别替代手工什么工具”的大局地图前，直接被要求独立填空编写 `day9_snipe_client.py`（陌生库 + 面向对象），导致无法独立完成、被迫反复问 AI，既效率低又产生“看似写完实则答不出原理”的假通过风险。
  - **SQL 顽固错因复现**：`K6 + K11` 连续两天混用（仍把“金额 >= 3000 的台数”写成 `COUNT(...)` + `HAVING >= 3000`）；题 1 在 `WHERE` 中直接写 `AVG(...)` 未独立开标量子查询；外键 `assets.status_id` 回潮误写为 `assets.id`；题 3 `GROUP BY` 手滑成 `ORDER BY`。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 及时暂停新任务并如实反馈真实体感，先退回“代码版 Navicat（`pymysql`）vs 代码版 Postman（`requests`）vs 自动监考工具（`pytest`）”大局地图拆解，逐块讲透 `Session`、`.json()`、`isinstance` 与 `.get` 改 `.delete` 后，随即在 5 分钟内无阻碍看懂并独立改写完成 `test_get_csv_asset(client)`。
- **根本原因与解决方案**：
  - **根因**：把“工程脚手架/第三方库胶水代码”和“基础手写逻辑”一刀切地要求从零独立盲写，违背真实工程实践与高效学习规律。
  - **解决方案（固化入 `PLAN.md`）**：从 Day 11 起切换为 **A/B 分层学习铁律**——A 类脚手架（`pytest` `conftest.py`/`yield`、`requests.Session`、`pymysql`、Locust 等）由 AI 先给大局地图 + 最简可跑完整示范 + 双层讲解，本人专注**跑通、读懂每一行、做轻量业务改写/挑刺纠偏、口述原理**；B 类（SQL 脱稿 + 10～15 行纯基础 Python）继续保持独立手写。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 遇到节奏或教法卡壳第一时间说实话、校准方法，比硬扛着假通过高效十倍；先搞懂“这个文件在整套测试里干嘛用”，代码立刻不再抽象。
  - SQL 切开 `CASE WHEN` 与 `HAVING` 只需盯死关键字：“其中 XX 的台数”= `SELECT` 多加一列（`CASE WHEN`），“只保留总数 >= N 的组”= 砍掉整行分组（`HAVING`）。

### Day 10 晚间抢跑（2026-12-24 晚，提前推进 Day 11 P1）
- **今日进度**：
  - **工程任务**：落地 `03-api-and-ai-tests/pytest-scripts/framework/` 完整四层最小骨架（`pytest.ini`、`api_client.py`、`db_util.py`、`conftest.py`、`test_assets_core.py`，共 7 条用例）；独立照改补写 6 行 `test_bug001_csv_text_cost_null_in_db` 回归用例并完成 3 道核心原理/AI 挑刺题验收（代码逻辑完成，待开 Docker 在 PyCharm 实跑拿真绿灯）。
- **遇到的报错 / 卡点现象**：
  - **2 处原理理解偏差**：① 挑刺 AI 只写 `assert resp.status_code == 200` 时，误以为非法借出应该报 `5xx`（忽略了 `5xx` 仅代表服务端故障，且 Snipe-IT 拦截实际返回 HTTP `200` 假象）；② 对 `db_util.py` 中 `autocommit=True` 的作用表述不准（以为是数据库本身未更新，实为 InnoDB `REPEATABLE READ` 旧快照导致测试连接看不到新数据）。
  - **体验与估时痛点**：在终端看代码无行号不直观（已改用 PyCharm 打开查看）；AI 估算时间严重虚高（把实际仅需 ~35 分钟的 P1 估成了 60～75 分钟，把仅耗 ~2 小时的日任务估成了 3.5～4 小时）。
- **根本原因与解决方案**：
  - 彻底纠偏“AI 只断言 200 假通过 + 漏查库”与“`autocommit=True` 防快照缓存假失败”；
  - 将**实测耗时基线**（SQL 3 题 25～35m / A 类模块 30～35m / 单块八股 15～20m）与 **PyCharm 看代码规范**正式写入 `PLAN.md`，确保后续新对话精准排量。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 能一眼揪出 AI 只断言 HTTP `200` 的“假通过”并补齐业务 `status` + 数据库落库双断言，比盲背框架语法更具岗位含金量。
  - 实事求是守住底线：没开 Docker 实跑出绿色 `passed` 的用例先如实标“代码完成待实跑”，绝不提前虚标通过。

### Day 11（2026-12-25）
- **今日进度**：
  - **基础任务**：完成 Day 11 SQL `1+2` 原始 SQL 脱稿验收（零概念盲区、零审题偏差，`K1`/`S4`/`C4` 3 项正式升级 `🟢`，累计通关 10 项）；完成 MySQL 索引底层原理、`EXPLAIN` 4 列与 6 大索引失效双层精讲及 3 道快答题检验。
  - **项目任务**：Day 11 P1 `pytest` 四层骨架代码已于昨夜抢跑完成（7 条用例待明日开 Docker 于 PyCharm 实跑拿绿灯）。
- **遇到的报错 / 卡点现象**：
  - **SQL 两处纯手滑语法错**：题 1 `from model` 漏写复数 `s`（报 `1146`）；题 2、题 3 `SELECT` 多列换行书写时漏掉列间英文逗号 `,`（报 `1064`）。
  - **MySQL 索引快答暴露 2 处概念卡点**：① 联合索引 `(model_id, status_id)` 跳过 `model_id` 只查 `WHERE status_id = 2` 时误判为走索引（忽略最左前缀原则）；② 对 `SELECT id, asset_tag WHERE asset_tag LIKE 'ASSET-%'` 同时答了“需要回表”和“`Using index`”自相矛盾（未建立“不需要回表 = 覆盖索引 = `Using index`”的绑定关系）。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 提交原始 SQL 逐行核验，精准定位表名拼写与换行漏逗号；通过 3 道索引实战小题当场测出并拆解联合索引排序规则（先姓后名）与二级索引叶子节点 `(索引列, 主键 id)` 结构。
- **根本原因与解决方案**：
  - SQL 概念与审题已全面过关，交卷前增加 5 秒标点拼写自检（复数表名 + 每列尾英文逗号 + 末尾分号）即可清零手滑；
  - 钉死 MySQL 两条核心绑定：联合索引跳过最左列即失效；二级索引自带主键 `id`，查列全在目录内即免回表（`Using index`），多查目录外列才需回表。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 交原始 SQL 批改能把“换行忘逗号”“漏字母 s”这类真进库必报错的隐蔽手滑直接抓出来，且成功推进 3 项核心能力正式通关。
  - 索引八股不能只靠听，拿 3 条真实表 SQL 现场判断一次，立刻能把“最左前缀”和“回表 vs `Using index`”的模糊点彻底拧正。


### Day 12（2026-12-26）
- **今日进度**：
  - **基础任务**：SQL 脱稿 3 题概念逻辑与新梯度「自连接」全对（`K3`/`K7`/`K10` 3 项升级 `🟢`，累计通关 13 项）；完成首批 12 张到期题卡闭卷摸底（0 ✅ / 2 🟡 / 10 ❌）；完成 pytest 补充八股与 MySQL 事务 ACID/隔离级别双层精讲与快答；完成用例设计「登录功能」基线作答（2.0/10）与 Python 手写反转/计数基础题；⑤ 段 Navicat `EXPLAIN` 实跑按时间盒保底规则跳过记入欠账。
  - **项目任务**：启动 Docker 清理 `test_assets_core.py` 底部重复练习函数，在 PyCharm 跑通 `framework/test_assets_core.py` 拿真绿灯 **`7 passed in 0.70s`**（含员工 `403` 越权）；完成空白重写 #1（`test_rewrite_01.py`，36m 摸底留档）。
- **遇到的报错 / 卡点现象**：
  - **首批题卡暴露严重遗忘（10/12 转红）**：仅亲自在 Snipe-IT 测过金额的 `D02`/`D05` 记住，测试流程、冒烟/回归定义、6 种设计方法与昨日索引原理均大片遗忘或说反（如把 `varchar` 漏单引号说成“数字漏单引号”）。
  - **空白重写 #1（未达 L2）与外部 AI 翻车现场**：36m 借助外部 AI 仍未完成 `pymysql` 部分，且外部 AI 写出 3 处硬错——① `@pytest.mark.parametrize` 参数未传进测试函数必报 `TypeError`；② 把 Snipe-IT 管理员业务拦截 `200 + status: error` 乱猜成 `403`；③ 把 `POST` 的 `status/payload` 响应结构胡乱套到 `GET /api/v1/hardware/{id}` 上必炸 `KeyError`。
  - **Python 基础语法起跑卡壳 & 用例基线无框架**：纯手写 Python 初试混入 SQL 逗号、漏冒号与 `return`（补 3 块基础积木后顺利写出全部 3 个函数，仅 `slice`/`loop` 命名写反）；用例设计「登录功能」仅答出 4 条零散想法（2.0/10）。
  - **SQL 标点手滑顽疾**：`C1` 逗号双杀（题 1 `FROM` 前多逗号、题 3 换行漏逗号）+ `C2` 题 1 `ON` 把 `=` 敲成 `,` + 3 题漏 `;`。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 检查 `test_assets_core.py` 末尾第 99–104 行发现多留了 Day 10 练习同名函数，在 PyCharm 删除并配齐 `SNIPEIT_TOKEN` / `SNIPEIT_STAFF_TOKEN` / `SNIPEIT_DB_PASS` 后一次跑通 7/7 绿灯；
  - 逐行对照真实 Snipe-IT 接口协议拆解 `test_rewrite_01.py` 中外部 AI 瞎猜字段与状态码的错误；对照 C++ 拆解 Python `for`/字符串前拼/`dict` 计数三块积木完成手写破冰。
- **根本原因与解决方案**：
  - 过往“听懂了但未隔天闭卷输出”导致早期理论高遗忘；已将 10 张红卡直接推入明日周测 #1 口面循环复盘，并在 Day 14（12/28）测试理论专场与 1/2 用例专题系统砸实；
  - 将今天亲眼抓到的外部 AI 瞎猜 `GET` 字段与 `403` 状态码案例纳入 Day 13 `ai-review-corrections.md` 真实纠偏素材；用例设计明日起强制套用 8 维 10 分骨架。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 诚实闭卷虽然分数难看（题卡 0/12、用例 2/10、重写未达 L2），但提前三周把真实盲区全照出来了，比“自我感觉良好进了面试被问穿”值钱一万倍。
  - 四层 pytest 框架在 PyCharm 拿到 `7 passed in 0.70s` 真绿灯，且亲手验证了 AI 不看真接口文档就会乱猜状态码和 JSON 结构，更加确认测试工程师做 Code Review 的核心价值。


### Day 13（2026-12-27，周测 #1 + pytest 扩充 + 体感检查点）
- **今日进度**：
  - **基础任务**：完成周测 #1 笔试（新表 SQL 2 题 + Python 1 题 **3/3 全通**，`K6`/`S1` 升级 `🟢` 累计 15 项，全错题本零红灯）与口面 11 张卡闭卷检验（`0 ✅ / 2 🟡 / 9 ❌`）；完成周日体感检查点与规则微调；完成 ④ 日练「搜索框」（2.0/10，融合“控件拆法 + 头尾 + 界易兼性安异”）与 Python 保序去重/众数手写题。
  - **项目任务**：安装 `pytest-html 4.2.0` 并配置 `pytest.ini` 5 标签与 HTML 报告；扩充框架至 **19 条用例**（`test_assets_core.py` 7 条 + `test_assets_extended.py` 12 条）；在 PyCharm 完成骨架填空与 3 处 AI 埋坑 Code Review，实跑通过 **`17 passed, 2 xfailed in 2.07s`** 并生成 `reports/report.html`；沉淀 4 个真实案例至 `03-api-and-ai-tests/ai-review-corrections.md`；新建 `02-test-cases/scene-design-answers.md` 永久归档每日用例设计 10 分参考答案。
- **遇到的报错 / 卡点现象**：
  - **口面概念串台与遗忘**：`T01` 仍误说测试在“发布前介入”（应为需求评审阶段介入）；`M09` 把 InnoDB 默认可重复读串台成“原子隔离级别”；Review 埋坑 3 时把已知 Bug 标记 `@pytest.mark.xfail` 串台写成 `@pytest.fixture`。
  - **界面展示问题**：前两日聊天中用 HTML `<details>` 折叠标签包裹的用例设计参考答案在当前聊天界面不可见，导致用户一直没看到 10 分参考答案。
  - **用例设计假设偏差**：测「搜索框」时因未先澄清需求，误把字母、负数、符号当成非法报错输入，且忘记打出自己亲手在 Snipe-IT 挖出的 `BUG-003`（`%`/`_` 通配符未转义）这张项目王牌。
- **排查过程（我用了什么命令/抓包/查库手段）**：
  - 在 PyCharm 逐条审查并修复 `test_assets_extended.py` 填空与 3 处埋坑，全量运行 `pytest` 核实 `17 passed, 2 xfailed in 2.07s` 且 `reports/report.html` 成功落盘；
  - 针对 `<details>` 隐藏问题立即在 `AI-RULES.md` 禁用折叠标签，直接展开两日完整答案并建档 `02-test-cases/scene-design-answers.md` 关联到 `PLAN.md`。
- **根本原因与解决方案**：
  - 动手做题稳、概念易忘的解法：保留每周体感检查，每天收尾附上「睡前 5 分钟 🔴 卡朗读清单」，明天 Day 14 系统重建测试基础理论；
  - 用例设计融合打法：保留用户顺手的“主流程 → 控件拆解”，外包“先澄清需求 + 界易兼性安异 + P0 优先级 + 深度点”。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 自动化框架正式从 7 条扩展到 **19 条全绿（含 `BUG-002`/`BUG-003` `XFAIL` 与独立 HTML 报告）**，加上 4 个真实 AI 纠偏案例，工程简历素材已经非常硬核。
  - 及时反馈沟通（SQL 换新表、取消纯空白默写、暴露 `<details>` 不可见）直接让学习效率翻倍。


### Day 14（2026-12-28，测试基础理论系统化 S 级）
- **今日进度**：
  - **基础任务**：完成全新「用户-订单」表 SQL 3 题（首写窗口函数 `ROW_NUMBER()` 通过，`K4`/`K11` 升 `🟢`，全部概念项 `K1`～`K11` 清绿，累计通关 17 项）；完成 12 张全红卡闭卷复盘（`0 ✅ / 3 🟡 / 9 ❌`）；系统完成测试基础理论 6 大模块精讲、即场口述与 Snipe-IT 真实测试类型映射；完成 ④ 日练「水杯」（2.1/10）与 Python 回文/两数之和；23:52 跳过 ⑤ 昨日复现记入欠账。
  - **项目任务**：完善 Snipe-IT 真实测试类型映射表供面试自述；归档「水杯」10 分答案至 `02-test-cases/scene-design-answers.md`。
- **遇到的报错 / 卡点现象**：
  - **概念记忆与串台顽疾**：12 张红卡仍有 4 张空白（`D06`/`D04`/`M06`/`M09`）与 2 处严重串台（`M03` 把回表/覆盖索引串到最左前缀、`M08` 把脏读说成不可重复读、`M05` 写反 `like%`）。
  - **Snipe-IT 测试类型归类 5 处高危误区**：把弱网防连点误归性能测试、把 `Pending` 强借误归安全测试、误以为未做静态测试（遗漏 4 案例 Code Review）、遗忘灰盒与白盒根因定界、把自动化描述为“用 pytest 抓取报错”。
  - **用例设计空心化 & Python 漏口述**：「水杯」通篇只背空壳目录未写具体可执行用例（2.1/10）；Python `is_palindrome`/`two_sum` 漏交运行输出与 30 秒口述思路。
  - **SQL 隐蔽边界漏洞**：题 2 `SUM(CASE WHEN orders.status = 'paid' THEN orders.amount ELSE 0 END)` 遇单笔已支付且 `amount IS NULL` 会返回 `NULL` 而非 `0`；句尾再次漏 `;`。
- **排查过程**：
  - 严格按《沟通与交互准则》逐项挑刺定位概念串台、归类硬伤与 SQL 隐蔽 `NULL` 边界，逐一给出规范说法、完整 Snipe-IT 映射表及「水杯」10 分示范答案。
- **根本原因与解决方案**：
  - 概念卡记忆不落地源于只扫眼未出声脱稿背诵，需在睡前 5 分钟逐条出声读熟；用例设计从明日「注册接口」起强制禁用空壳名词，每个维度后必须跟 ≥2 条“具体操作 + 预期结果”。
- **今日收获 / 避坑总结（1~2 句话）**：
  - 全部 11 项 SQL 概念（`K1`～`K11`）彻底清绿，并打通了 `ROW_NUMBER()` 分组 Top-N 与测试基础理论全景；把弱网≠性能、Pending 强借≠安全这类面试高危归类错误提前拧正，避免进场露怯。
