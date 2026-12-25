# SQL 错题本与科学诊断档案（脱稿盲写专用）

> **科学追踪机制**：把所有 SQL 错误严格拆分为 **3 类根因**——`🧠 概念盲区（真不懂）`、`🧩 审题/结构偏差（逻辑没对齐）`、`⚡ 粗心手生（懂但手滑）`，并按 **Day 1 → Day 2 → Day 3 → …** 纵向记录每天的错题画像。  
> **AI 每日定向出题规则**：每天开场读取本档案，按 **“先灭概念盲区 → 再训审题结构 → 全程用 10 秒自检卡粗心”** 组合出 **2～3 道脱稿盲写题**；同一错因**连续 3 天零失误**才升级为 `🟢 已通关`。

---

## 一、三大根因科学分类库（总览）

### 🧠 类型 1：概念 / 原理盲区（根本不懂或理解有偏差 → 需先讲透原理 + 专题验证）
| 编号 | 核心知识点 | 曾犯典型错误 | 底层原理 / 正确理解 | 当前状态 |
| :--- | :--- | :--- | :--- | :---: |
| K1 | **`LEFT JOIN` 的 `ON` vs `WHERE`** | 把右表过滤条件放 `WHERE`，或不知道 `ON` 后能接 `AND` | `ON ... AND` 在拼接前滤右表（保住左表全量）；`WHERE` 在拼接后滤整表，会把右表为 `NULL` 的行干掉使 `LEFT JOIN` 退化成 `INNER JOIN`（反查缺失 `WHERE 右表.id IS NULL` 除外） | 🟢 已通关（连续3天零失误） |
| K2 | **`LEFT JOIN` vs `INNER JOIN` 适用边界** | 不确定该用哪种连接，或混写成 `LEFT INNER JOIN` | 只问一句：左表没匹配上的行还要不要？要保留（含未/所有/即使…也保留）→ `LEFT JOIN`；只要交集 → `INNER JOIN` | 🟢 已通关（连续3天零失误） |
| K3 | **`AVG()` 跳过 `NULL` 的分母机制** | 误以为 `AVG()` 把 `NULL` 当 0 计入分母；标量子查询直接写 `AVG(purchase_cost)` 漏包 `IFNULL` | `AVG(col)` 默认跳过 `NULL`（分母只算非空行数）；若需空值按 0 摊入，必须写 `AVG(IFNULL(col, 0))` | 🟡 观察中（连续2天零失误） |
| K4 | **SQL 逻辑执行顺序与标量子查询独立性** | 误以为从右往左执行；在 `WHERE` 误用 `SELECT` 别名；**在 `WHERE` 中直接写 `purchase_cost > AVG(...)` 且混进另一张表的子查询** | 执行顺序：`FROM / JOIN ... ON` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`；`WHERE` 逐行执行时聚合尚未算出，**绝不能直接写 `AVG`/`SUM`/`COUNT`**，必须单开独立标量子查询 `(SELECT AVG(...) FROM ...)` | 🟡 观察中（连续1天零失误） |
| K5 | **逻辑外键 vs 物理外键** | Navicat「外键」页签为空就找不到表关联关系 | Snipe-IT 靠代码维护逻辑外键；去「设计表 → 索引」找 `*_id` / `assigned_to` 连对方主表 `id` | 🟢 已打通 |
| K6 | **分组压扁原理与 `HAVING` 定位** | 分组后仍写 `SELECT *` 或带明细列 `id`；无分组却乱写 `HAVING`；错用 `HAVING` 代替行级 `CASE WHEN` 条件聚合 | `GROUP BY` 把多行压扁成 1 行，明细列失效，`SELECT` 只能写分组列 + 聚合函数；没分组绝不写 `HAVING`；`HAVING` 仅滤聚合后的整组，判断单行条件放 `SELECT` 的 `CASE WHEN` | 🟡 观察中（连续1天零失误） |
| K7 | **`COUNT(*)` vs `COUNT(可空列)`** | 统计已领用数用 `COUNT(name)`；左连接统计每人数/每型号数写 `COUNT(*)` / `COUNT(id)` / `COUNT(department_id)` | `COUNT(*)` 数总行数（左连接未匹配行也会被算成 1）；统计非空/右表真实数量必须用 `COUNT(右表.id)` 或 `COUNT(可空列)` | 🟡 观察中（连续2天零失误） |
| K8 | **单层 `WHERE` 唯一性与子查询隔离** | 同层连写两个 `WHERE`；子查询内引用外层 `AS` 别名 | 同层只能写 **1 个 `WHERE`**，多条件用 `AND`；子查询是独立范围，不认识外层别名 | 🟢 已通关（连续3天零失误） |
| K9 | **基础语法概念（`FROM`、`*`、`IN`、判空、`AS` 位置）** | `FROM` 写列名、`name *` 混写、`IN ('A' or 'B')`、`= null`、`HAVING` 里写 `AS` | `FROM` 只跟表名；`*` 与列名二选一；`IN` 用逗号；判空只用 `IS [NOT] NULL`；`AS` 只在 `SELECT` 定义 | 🟢 基本通关 |
| K10 | **列表子查询骨架、单列约束与多值 `IN`** | `FROM assets IN id (...)`；子查询返回 2 列；`WHERE name = ('A' 'B')`、`name IS ('A', 'B')` 或 **`is in (...)`**；裸写 `OR 'B'`；`AND/OR` 混用不加括号 | 标准骨架：`FROM 子表 WHERE 子表.外键 IN (SELECT 主表.id FROM 主表 WHERE ...)`；① `IN` 放 `WHERE`；② 括号内只 `SELECT` 1 列；③ 多值必用 **`IN ('A', 'B')`**（SQL 无 `IS IN`，`IS` 仅用于 `NULL`/布尔值） | 🟡 观察中（连续2天零失误） |
| K11 | **`CASE WHEN` 条件分组统计语法与位置** | 写出残缺 `sum(THEN 1)` / `sum(THEN 0)`；把 `SUM(CASE WHEN ... END)` 误写到 `GROUP BY` 下方；错用 `HAVING` 替代单行条件计数 | 完整写法 **`SUM(CASE WHEN 条件 THEN 1 ELSE 0 END)`**（或 `COUNT(CASE WHEN 条件 THEN 1 END)`）作为一列统计表达式**必须放在 `SELECT` 列表里**；`GROUP BY` 只放分组键 | 🟡 观察中（连续1天零失误） |

---

### 🧩 类型 2：审题 / 表结构对齐偏差（懂语法，但审题漏条件或字段选错 → 需圈关键字训练）
| 编号 | 偏差模式 | 典型错例 | 纠偏动作 | 当前状态 |
| :--- | :--- | :--- | :--- | :---: |
| S1 | **`ON` 错连两张表的 `id` 或无关字段** | `assets.id = models.id`、`assets.id = status_labels.id`、`assets.id IN (SELECT id FROM status_labels ...)`、`users.id = assets.purchase_cost` | 写 `ON` 或 `IN` 子查询前先看清主表里的外键名：`assets.model_id = models.id`、`assets.status_id = status_labels.id`、`users.id = assets.assigned_to` | 🟡 观察中（连续1天零失误） |
| S2 | **`LEFT JOIN` 主表方向选反** | 要求保留所有员工/资产时，把另一张表放了 `FROM` 左边 | 保留谁的全量，谁就放 `FROM` 左边 | 🟡 观察中 |
| S3 | **缺乏写 `GROUP BY` 的意识（见“每个/各”或聚合列混写时漏写）** | 写了 `COUNT(...)` + 普通列却没有写 `GROUP BY` 的条件反射 | 动笔前先自问：**有没有“每个/各”？`SELECT` 里是不是同时有普通列和聚合函数？** 有就立刻写出 `GROUP BY 主键, 展示列`（带主键防同名合并） | 🟢 已通关（连续3天零失误） |
| S4 | **软删除条件写反及子查询内外层漏同步** | 将“未软删除”误写为 `deleted_at IS NOT NULL`；子查询加了过滤外层漏加 | 牢记：**`deleted_at IS NULL` 才是未删除**（删除时间为空）；主查询与子查询各自独立核对过滤范围 | 🟢 已通关（连续3天零失误） |
| S5 | **业务字段、聚合函数与边界审错** | 用 `status_id` 误代 `assigned_to`、求总金额误用 `COUNT`、“大于等于”写成 `>`、“排除”写成 `=`、漏写 `LIMIT` | 动笔前划掉题干关键字：总和(`SUM`) / 计数(`COUNT`) / 排除(`!=`) / 大于等于(`>=`) / 严格大于(`>`) / 前 N 名(`LIMIT N`) | 🟡 观察中（连续1天零失误） |

---

### ⚡ 类型 3：粗心 / 手生失误（懂原理，脱离自动补全后手滑 → 需交卷前 10 秒自检）
| 编号 | 粗心模式 | 典型错例 | 10 秒防错自检项 | 当前状态 |
| :--- | :--- | :--- | :--- | :---: |
| C1 | **`SELECT` 逗号失误（末列多逗号 / 换行漏列间逗号）** | `select asset_tag, name, purchase_cost, from assets`；**多列换行写时漏掉前几列末尾英文逗号 `,`** | 交卷前专盯两处：① **换行不等于分隔符，除 `FROM` 前最后一列外，上面每列末尾必加 `,`**；② `FROM` 前紧挨着不能多 `,` | 🔴 回潮待清零 |
| C2 | **关键词 / 表名 / 列名拼写与多余空格** | `form`、`selsect`、`limt`、`VAG`、`ona.`、`assets .id`、`usrsname`、**`from model`（漏 `s`）**、**`count (assets.id)`（函数名后多空格）** | 快扫关键词与复数表名拼写（`models`/`assets`/`users`）；**MySQL 聚合函数 `COUNT(`/`SUM(`/`AVG(` 左括号必须紧贴函数名，禁止加空格** | 🔴 待清零 |
| C3 | **别名与原表名混用/叠加（`1054`）** | `a.assets.deleted_at`、起了别名 `a` 后又写 `assets.` | 整句二选一：要么全用别名，要么全用原表名 | 🟡 观察中 |
| C4 | **多表漏写表前缀（`1052`）或漏写 `LEFT JOIN`** | `ON assigned_to = id`、连写两个 `ON` | 多表一律 `表名.列名`；每增一表必完整写 `JOIN ... ON ...` | 🟢 已通关（连续3天零失误） |
| C5 | **引号使用不清（单引号/反引号/双引号/不加）与中英文标点混用** | 中文逗号 `，`、中文括号 `（）`、文字 `R&D` 漏引号、列名误加引号、分不清 `''`/`""`/反引号/不加 | **MySQL 引号铁律**：① 查内容（**文字、日期**）套英文单引号 `''`（如 `'Pending'`、`'2029-01-01'`）；② **数字、`NULL`、普通表名/字段名**啥都不加；③ **中文或带空格的别名**套反引号 `` ` ``（如 `` AS `资产数量` ``）；④ **双引号 `""` 基本不用**；全英文半角符号 | 🟢 已通关（连续3天零失误） |

---

## 二、每日错题演进日志（Day 1 → Day 3 纵向诊断）

### Day 1（2026-12-15）｜主题：单表查询 + 基础聚合分组（10 题 + 晚间 5 题）
- **🧠 概念盲区**：初识 SQL 骨架，混淆 `SELECT` 列与 `FROM` 表名、`*` 与列名混写、`IN` 误用 `or`、`WHERE`/`HAVING` 与两个 `BY` 时机不清、`COUNT(非空列)` 误代 `COUNT(可空列)`、`AS` 放错位置、`!= null` 判空错。
- **🧩 审题偏差**：误用 `status_id` 代 `assigned_to`；同时算总数与已领用数时误加 `WHERE`；“大于”带等号、“排除”写反、漏 `LIMIT`。
- **⚡ 粗心手生**：关键词拼写错（`selsect`/`cout`/`ESC`/`limt`）、表名拼错（`assest`）、误输中文逗号 `，`、列名误加单引号。
- **当日纠偏成果**：建立“先空 `SELECT`，先定 `FROM/WHERE/GROUP BY` 再填表头”解题法，单表核心语法框架基本跑通。

### Day 2（2026-12-16）｜主题：单表盲测 3 题 + 多表 `JOIN` / 子查询 10 题
- **🧠 概念盲区**：单表盲测时分组仍多带明细列 `id`、判空回潮写成 `= null`；初学多表不知两表字段名不同怎么连 `ON`；出现 `LEFT INNER JOIN` 混写；三表联查重复写 `FROM` 表名；`LEFT JOIN` 计数仍习惯写 `COUNT(*)`；对 `WHERE a.id IS NULL` 选主键原理有疑问（已讲透）。
- **🧩 审题偏差**：求总金额误用 `COUNT`、部门条件误写成 `u.username = R&D`、要保留全员工却把 `assets` 放左表、列表子查询外层误写 `where id in`（应为 `category_id`）、数字少写一个 `0`。
- **⚡ 粗心手生**：漏写 `FROM`/`ON`、末尾多逗号、`AVG` 拼成 `VAG`、`limt` 拼错、中文括号/逗号、多表 `COUNT(id)` 漏前缀、`'Laptop '` 尾部多空格。
- **当日纠偏成果**：打通 `*_id` 关联主表 `id` 规律、理解“每个 = `GROUP BY`”与单引号口诀，三表 `INNER JOIN` 与 `LEFT JOIN` 反查成功跑通。

### Day 3（2026-12-17）｜主题：Navicat Snipe-IT 真库 3 题 + 晚间脱稿盲写 3 题
- **🧠 概念盲区**：
  - 真库实操首次遇到**无物理外键**（已掌握去「索引」找逻辑外键）；
  - 晚间脱稿暴露三大核心概念盲区：**`LEFT JOIN` 右表条件应放 `ON ... AND` 而非 `WHERE`（K1）**、**何时用 `LEFT` vs `INNER`（K2）**、**同层写双 `WHERE` + 无分组乱写 `HAVING`/`COUNT`（K6/K8）**；并主动复盘补齐 **`AVG()` 跳过 `NULL`（K3）** 与 **SQL 逻辑执行顺序（K4）**。
- **🧩 审题偏差**：脱稿 3 题中把 `ON` 错写成 `assets.id = models.id` / `users.id = status_labels.id`（S1）；漏写 `GROUP BY`（S3）；子查询外层漏加 `deleted_at IS NULL`（S4）；漏写 `LIMIT 3`（S5）。
- **⚡ 粗心手生**：真库实操踩出 **`1054`（别名叠加/混用）** 与 **`1052`（`ON` 漏表前缀）**；拼写失误（`form`/`ona.`/`ssets`/`asset.`/`moders`/`b.usersname`）；脱稿 2 题连续出现 **`SELECT` 末尾多逗号（C1）**。
- **Day 4 定向出题策略（已锁定）**：
  - 重点专攻 **`K1（LEFT JOIN 的 ON ... AND）+ S1（正确找 *_id 外键）+ S4/K8（子查询内外层单 WHERE + AND）+ C1（零末尾逗号）`**，出 2～3 道脱稿短题精准验收！

---

## 三、后续每日打卡模板（Day 4～Day 25 追加）

### Day 4（2026-12-18）｜主题：Day 4 脱稿盲写 3 题（K1/S1/S4/K8/C1 定向验收）
- **今日脱稿题表现**：0 / 3 一次通过
- **🧠 概念盲区命中**：
  - **K1**：题 1 将 `assets.deleted_at` 条件放进 `WHERE`，导致 `LEFT JOIN` 退化；
  - **K6/S3**：**缺乏写 `GROUP BY` 的条件反射意识**——题 1 写了 `COUNT(...)` 与 `users.username` 却完全漏写 `GROUP BY`；题 2 写了 `GROUP BY` 但误写成表名 `models` 而非列名 `models.id, models.name`；
  - **K7**：题 1 `LEFT JOIN` 计数误用 `COUNT(department_id)`，未用 `COUNT(assets.id)`。
- **🧩 审题偏差命中**：
  - **S1**：题 2 `ON` 仍误连 `assets.id = models.id`（未用外键 `assets.model_id`）；
  - **S4/S5**：3 题全部将“未软删除”写反为 `deleted_at IS NOT NULL`（正确应为 `IS NULL`）；题 1 漏写主表 `users.deleted_at IS NULL`；题 3 外层漏写 `purchase_cost IS NOT NULL`。
- **⚡ 粗心手生命中**：
  - **C2**：题 3 子查询结尾写出残缺语法 `is not`（漏 `NULL`），会直接报 `1064` 语法错；多条 SQL 未加分号 `;`。
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - `K8`（单层 `WHERE`）、`C1`（末尾多逗号）今日未犯，升为 `🟡 观察中`（连续 3 天零失误才转 `🟢`）；
  - 明日（Day 5）继续锁定：**`deleted_at IS NULL`（未软删除语义）+ `K1`（`ON ... AND`）+ `S1`（`*_id` 外键）+ `K6/K7`（`GROUP BY 列名` 与 `COUNT(右表.id)`）**。

### Day 5（2026-12-19）｜主题：Day 5 脱稿盲写 3 题（IS NULL / GROUP BY / K1 / S1 / C5 定向验收）
- **今日脱稿题表现**：0 / 3 一次通过
- **🧠 概念盲区命中**：
  - **K1/K2**：题 1 要求保留 0 借用员工却用了 `INNER JOIN`，且仍将 `assets.deleted_at IS NULL` 放进 `WHERE`；题 2 统计有效状态资产宜用 `INNER JOIN`。
  - **K6/S3**：题 1 仍无 `GROUP BY` 条件反射意识，写了 `users.username` + `COUNT()` 却完全漏写 `GROUP BY`；题 2 正确写出了 `GROUP BY status_labels.name`（列名非表名，有进步）。
  - **K7**：题 1 `count(id)` 缺表前缀且未写 `COUNT(assets.id)`。
  - **K8 衍生 / 列表子查询**：题 3 外层 `FROM assets` 却写了 `WHERE status_labels.name IN (...)`（报错 `1054`），应为 `WHERE status_id IN (SELECT id FROM status_labels ...)`；`WHERE name = 'A' or 'B'` 逻辑表达式错误，应为 `IN ('A', 'B')`。
- **🧩 审题偏差命中**：
  - **S1**：题 1 `ON` 错连 `users.id = assets.purchase_cost`（应为 `assets.assigned_to`）；题 2 `ON` 错连 `assets.id = status_labels.id`（应为 `assets.status_id`）。
  - **S4**：未再将“未软删除”写反成 `IS NOT NULL`（有进步），但题 2、题 3 均漏写 `assets.deleted_at IS NULL`。
  - **S5**：题 2 “总采购额”误用 `count(purchase_cost)`（应为 `SUM`），“大于等于 2”误写为 `> 2`（应为 `>= 2`）；题 3 多查了 `id` 列。
- **⚡ 粗心手生命中**：
  - **C2**：题 3 `esc`（应为 `ASC`）、`limt`（应为 `LIMIT`）、`'Pending '` 尾部多空格；多条 SQL 未加 `;`。
  - **C4**：题 1 `count(id)` 漏表前缀（`1052`）。
  - **C5**：题 1 中文别名误套单引号 `as '在借台数'`（应为反引号 `` AS `在借台数` ``）；题 2 日期单引号 `'2025-01-01'` 正确。
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - `K8`（单层 `WHERE`）、`C1`（末尾零多逗号）**连续 2 天零失误**，明日再零失误即转 `🟢 已通关`；
  - 明日（Day 6）继续专攻：**`S1`（先查表确认外键名再写 `ON`）+ `K1/K2`（`LEFT JOIN` 配 `ON ... AND`）+ `S3`（写聚合必写 `GROUP BY`）+ 列表子查询 `WHERE 外键 IN (SELECT id ...)` + `C5`（中文别名反引号）**。

### Day 6（2026-12-20）｜主题：Day 6 脱稿盲写 3 题（K8/C1 冲绿灯 + K1/K10/S1/S4/S5 专项验收）
- **今日脱稿题表现**：0 / 3 一次通过（已自主复盘定位全部错因并完成真库订正）
- **🧠 概念盲区命中**：
  - **K1**：题 1 将左表条件（`models.deleted_at IS NULL`）放进 `ON`、右表条件（`assets.deleted_at IS NULL`）放进 `WHERE`，**正好放反**（左表删不掉、曾有已删资产的型号在 `WHERE` 阶段被整行误杀）；
  - **K6**：题 2 漏写 `HAVING` 聚合筛选（总采购额 `>= 5000`）；`GROUP BY` 仅按 `users.username` 未带 `users.id`（存在同名合并隐患）；
  - **K10**：题 3 再次命中外键错连（`assets.id IN (SELECT status_labels.id ...)`，应为 `assets.status_id`）、裸写 `OR 'Pending'` 布尔陷阱，且新暴露 **`AND` 优先级高于 `OR` 未加括号**（导致 `deleted_at IS NULL` 只约束后半段）。
- **🧩 审题偏差命中**：
  - **S1**：题 3 外层误用 `assets.id` 对齐 `status_labels.id`；
  - **S4**：题 3 外层主查询漏写 `assets.deleted_at IS NULL`（未与子查询同步）；
  - **S5**：题 2 漏“总采购金额 `>= 5000`”条件；题 3 漏 `purchase_cost IS NOT NULL`（MySQL 升序 `ASC` 时 `NULL` 排最前，会直接挤占 `LIMIT 3`）。
- **⚡ 粗心手生命中**：
  - **C2**：题 2 `ssigned_to` 漏写字母 `a`；题 3 `assets .id` 点号前多空格；
  - **C4**：题 2 聚合列 `purchase_cost`、`ssigned_to` 漏表前缀；
  - *(规范优化项：题 1、题 2 `ORDER BY` 重复写聚合表达式未复用别名；题 2 `INNER JOIN` 后多写冗余条件 `assets.assigned_to IS NOT NULL`。)*
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - **`K8`（单层 `WHERE`）、`C1`（末尾零多逗号）连续 3 天零失误，正式升级 `🟢 已通关`**；
  - `K2`（`LEFT`/`INNER` 选择）、`S3`（`GROUP BY` 意识）、`C5`（引号/反引号）今日未犯，升为 `🟡 观察中（连续1天零失误）`；
  - 明日（Day 7）继续锁定红灯核心：**`K1`（记死口诀：左表放 `WHERE`，右表放 `ON ... AND`）+ `K10`（列表子查询 `WHERE 外键 IN (...)` + `IN` 替代 `OR`）+ `S4/S5`（内外层软删除同步 + `HAVING` + `IS NOT NULL` 防 `ASC` 顶置空值）+ `C2/C4`（拼写与表前缀）**。

### Day 7（2026-12-21）｜主题：Day 7 脱稿盲写 3 题（首破 1/3 一次全对，列表子查询骨架定向攻坚）
- **今日脱稿题表现**：**1 / 3 一次通过**（题 2 `INNER JOIN` + `GROUP BY 主键` + `HAVING` + 表前缀 + 别名排序一次全对；题 1 仅错 1 处 `COUNT(*)`）
- **🧠 概念盲区命中**：
  - **K7**：题 1 `LEFT JOIN` 计数回潮写成 `COUNT(*)`（将 0 台资产状态误计为 1），应为 `COUNT(assets.id)`；
  - **K10**：题 3 列表子查询骨架混乱——① `IN` 误写进 `FROM`（`from assets in id (...)`，应在 `WHERE assets.model_id IN (...)`）；② 子查询返回了 2 列（`models.id, models.name` 触发 `Operand should contain 1 column(s)`），单列 `IN` 只能返 1 列；③ 多值误写 `= ('ThinkPad X1' 'MacBook Pro')`（漏 `IN` 且漏逗号，MySQL 会把相邻字符串隐式拼接）；
  - **K6**：题 3 无 `GROUP BY` 却误用 `HAVING purchase_cost > 0`（行级过滤应放 `WHERE`）。
- **🧩 审题偏差命中**：
  - **S1**：题 3 外层子查询关联仍错用 `id` 而非外键 `assets.model_id`；
  - **S5**：题 3“采购金额不为空”误写为 `purchase_cost > 0`（应为 `IS NOT NULL`，`> 0` 会误删 0 元资产）。
- **⚡ 粗心手生命中**：
  - 今日 `C1`/`C2`/`C4`/`C5` 均未命中（题 3 漏逗号属 `IN` 语法结构错误，归入 `K10`）。
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - `K2`、`S3`、`C5` 推进至 **`🟡 观察中（连续2天零失误）`**（明日再稳即转 `🟢`）；
  - `K1`（左 `WHERE` 右 `ON`）、`S4`（软删除同步）、`C2`（拼写）、`C4`（表前缀）今日零失误，升为 `🟡 观察中（连续1天零失误）`；
  - 明日（Day 8）专攻剩余 4 个红灯：**`K7`（`LEFT JOIN` 必用 `COUNT(右表.id)`）+ `K10/S1`（列表子查询标准骨架 `WHERE 子表.外键 IN (SELECT id ...)` + 单列返回 + `IN ('A', 'B')`）+ `K6`（无分组绝不写 `HAVING`）+ `S5`（判空必用 `IS NOT NULL`）**。

### Day 8（2026-12-22）｜主题：基础三题型收官突破（速度大幅提升，仅剩 2 处语法微瑕）
- **今日脱稿题表现**：**1 / 3 一次通过**（题 3 全对；题 1、题 2 核心骨架与逻辑全对，仅各命中 1 处微瑕，书写速度显著提升）
- **🧠 概念盲区命中**：
  - **K10**：题 2 列表子查询骨架、外键 `status_id`、单列返回、英文逗号、无分组不写 `HAVING`、`IS NOT NULL` 全部写对，仅将多值匹配误写为 `status_labels.name is ('Ready to Deploy', 'Archived')`（`IS` 仅用于 `NULL`/布尔值，匹配集合必须用 `IN`）。
- **🧩 审题偏差命中**：
  - 今日**零审题偏差**（`S1`～`S5` 全对）。
- **⚡ 粗心手生命中**：
  - **C2**：题 1 `count (assets.id)` 在函数名 `count` 与左括号 `(` 之间多敲了一个空格（MySQL 默认未开启 `IGNORE_SPACE` 时会直接报语法/函数不存在错误，必须紧贴写 `COUNT(assets.id)`）。
- **状态升级（🔴→🟡→🟢）与明日科学升级策略（告别重复同题型，开启进阶梯度）**：
  - **`K2`（`LEFT`/`INNER` 选择）、`S3`（`GROUP BY` 条件反射）、`C5`（引号/反引号）连续 3 天零失误，正式升级 `🟢 已通关`**（累计已通关 7 项）；
  - `K1`、`S4`、`C4` 推进至 `🟡 观察中（连续2天零失误）`；`K6`、`K7`、`S1`、`S5` 全面脱红升为 `🟡 观察中（连续1天零失误）`；
  - **明日（Day 9）出题机制科学换挡**：基础三题型肌肉记忆已成型，继续重复原题边际收益递减。从 Day 9 起切换为 **“1 道历史冷门错点混搭抽查 + 2 道新梯度进阶题”**：
    1. **混搭防遗忘题**：随机融合 `LEFT JOIN ... WHERE 右表.id IS NULL`（反查缺失）+ `K3` `AVG(IFNULL(col, 0))` + 标量子查询 `> (SELECT AVG(...))` + `S2` 主表方向 + `COUNT(` 紧贴括号与 `IN`；
    2. **新梯度进阶题**：按 `PLAN.md` 梯度正式解锁 **`CASE WHEN` 条件分组统计**（单次扫描同时算总数与已借出数，呼应 Day 1 曾卡过的痛点）与 **三表联查**（后续 Day 10～12 再解锁自连接与窗口函数 `ROW_NUMBER()` 分组 Top-N）。

### Day 9（2026-12-23）｜主题：`1+2` 进阶换挡首日（`CASE WHEN` + 三表联查 + 冷门混搭抽查）
- **今日脱稿题表现**：0 / 3 一次通过（已完成自主批改定位全部错因；反查缺失 `LEFT JOIN ... IS NULL`、主表方向 `S2`、`ON ... AND` 与三表 `INNER JOIN` 骨架均跑通）
- **🧠 概念盲区命中**：
  - **K10**：题 1 将多值匹配误写成 `users.username is in (...)`（SQL 中只有 `IN (...)`，没有 `IS IN`）；
  - **K11（新增）**：题 2 首次手写 `CASE WHEN` 出现残缺写法 `sum(THEN 1)` / `sum(THEN 0)`，且将完整写对的 `SUM(CASE WHEN ... END)` 误放到了 `GROUP BY` 下方（应移回 `SELECT` 列表）；
  - **K6 + K11**：题 2 用 `COUNT(purchase_cost)` + `HAVING >= 5000` 代替行级条件聚合（`HAVING` 滤的是聚合后的分组结果，判断单台价格 `>= 5000` 应放进 `SELECT` 的 `CASE WHEN`）；
  - **K7（回潮）**：题 2 统计 `LEFT JOIN` 有效资产总数回潮写成 `COUNT(*)`（会把 0 资产型号空行误计为 1，必用 `COUNT(assets.id)`）；
  - **K3**：题 3 标量子查询直接写 `AVG(purchase_cost)`，漏包 `IFNULL(purchase_cost, 0)`（默认跳过 `NULL` 不计入分母）。
- **🧩 审题偏差命中**：
  - 无新增 `S1`～`S5` 结构选错（`LEFT JOIN` 方向与三表外键关联均未出错）。
- **⚡ 粗心手生命中**：
  - **C2**：题 1 `usrsname` 拼写错误（应为 `username`）。
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - `K1`、`S4`、`C4` 维持 `🟡 观察中（连续2天零失误）`（今日为自评摘要未见原始 SQL，明日本轮提交原始 SQL 复验零失误再正式转 `🟢`）；`K3`/`K6`/`K7` 回调红灯，新增 `K11` 红灯；
  - **明日（Day 10）定向出题策略**：继续 `1 + 2` 模式，精准围剿 **`K11`（`CASE WHEN` 完整放 `SELECT`、禁与 `HAVING` 混用）+ `K7`（`COUNT(右表.id)`）+ `K10`（纯 `IN` 无 `IS IN`）+ `K3`（`AVG(IFNULL)`）+ `C2` 拼写**，同步加入三表联查/自连接进阶。

### Day 10（2026-12-24）｜主题：`1+2` 红灯围剿（`K3`/`K7`/`K10` 改善，但 `K6+K11` 连续两天混用与 `K4` 暴露）
- **今日脱稿题表现**：0 / 3 一次通过（自评批改汇总：`AVG(IFNULL)`、`IN`、`LEFT JOIN` `COUNT(右表.id)` 均有真实改善）
- **🧠 概念盲区命中**：
  - **K4（标量子查询独立性与 `WHERE` 禁聚合）**：题 1 在 `WHERE` 中直接写 `purchase_cost > AVG(IFNULL(purchase_cost, 0))` 且塞进了 `status_labels` 子查询；`WHERE` 逐行过滤时聚合值尚未计算，且子查询不继承外层条件，必须单开独立括号 `(SELECT AVG(IFNULL(purchase_cost, 0)) FROM assets WHERE deleted_at IS NULL)`；
  - **K6 + K11（连续 2 天混用！）**：题 2 统计“采购金额 `>= 3000` 的台数”仍误写为 `COUNT(purchase_cost)` + `HAVING >= 3000`，将单行属性条件当成分组门槛；牢记切分口诀——“**其中** XX 的台数”= 给结果表多加一列，放 `SELECT` 的 `SUM(CASE WHEN ...)`；“**只保留**总数 `>= N` 的组”= 删掉整行分组，才放 `HAVING`。
- **🧩 审题偏差命中**：
  - **S1（回潮）**：题 1 `IN` 子查询匹配字段错用 `assets.id` 替代外键 `assets.status_id`；
  - **S5**：题 1 要求返回明细列 `purchase_cost`，误写成了 `COUNT(purchase_cost)`。
- **⚡ 粗心手生命中**：
  - **C2**：题 3 在 `WHERE` 后把 `GROUP BY` 手滑写成了 `ORDER BY`，导致分组缺失且 `HAVING` 排在 `ORDER BY` 后面。
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - `K3`、`K7`、`K10` 今日未犯，升为 `🟡 观察中（连续1天零失误）`；`K4`、`S1` 转为 `🔴 待专项验收`，`K6`、`K11` 维持 `🔴` 重点围剿；`K1`/`S4`/`C4` 因未见原始 SQL 文本仍维持 `🟡 观察中（连续2天零失误）`；
  - **明日（Day 11）定向出题策略**：请提交**原始 SQL**逐字批改（顺手验 `K1`/`S4`/`C4` 冲绿），集中火力根治 **`K6+K11`（`CASE WHEN` vs `HAVING` 同题切分）+ `K4`（独立标量子查询）+ `S1`（外键对齐）**。

### Day 11（2026-12-25）｜主题：重大突破——零概念盲区、零审题偏差（3 项冲绿，仅剩 2 处语法手滑）
- **今日脱稿题表现**：0 / 3 语法零错通过，但**3 / 3 概念逻辑与审题 100% 全对**（贴原始 SQL 逐字核验）
- **🧠 概念盲区命中**：**无！**（`K4` 独立标量子查询、`K6+K11` `CASE WHEN` vs `HAVING`、`K3` `AVG(IFNULL)`、`K7` `COUNT(assets.id)`、`K10` `IN`、`K1` 左 `WHERE` 右 `ON` 全部一次写对）
- **🧩 审题偏差命中**：**无！**（`S1`～`S5` 全部一次写对）
- **⚡ 粗心手生命中**：
  - **C2**：题 1 子查询 `from model` 漏写 `s`（下面条件又写了 `models.`，MySQL 会报 `1146` 表不存在）；
  - **C1（新变体回潮）**：题 2、题 3 在 `SELECT` 多列换行写时，漏写了前几列末尾的英文逗号 `,`（进 MySQL 会直接报 `1064` 语法错；另 3 题末尾均未补 `;`）。
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
  - **`K1`（左 `WHERE` 右 `ON`）、`S4`（软删除同步）、`C4`（多表表前缀）正式升级 `🟢 已通关`**（累计通关达 **10 项**！）；
  - `K4`/`K6`/`K11`/`S1` 全部脱红转 `🟡 观察中（连续1天零失误）`；`K3`/`K7`/`K10` 推进至 `🟡 观察中（连续2天零失误）`（明日再稳即全转 `🟢`）；
  - **明日（Day 12）定向出题策略**：`1 + 2` 进阶——交卷前强制 5 秒专扫 **表名复数拼写 + `SELECT` 每列尾逗号 + 末尾 `;`**；顺势冲 `K3`/`K7`/`K10` 绿灯，并按 `PLAN.md` 梯度解锁 **自连接 & 窗口函数 `ROW_NUMBER()` 分组 Top-N**！

---

### Day X（YYYY-MM-DD）｜主题：
- **今日脱稿题表现**：X / Y 一次通过
- **🧠 概念盲区命中**：
- **🧩 审题偏差命中**：
- **⚡ 粗心手生命中**：
- **状态升级（🔴→🟡→🟢）与明日出题策略**：
