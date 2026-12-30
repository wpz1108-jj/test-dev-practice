# 每日基础知识点速查手册（Day 1 ～ Day 25）

> **用途**：专门收录每天学习的基础理论与语法速查（不含项目日志），按 **Day 1 / Day 2 / Day 3 ...** 顺序归档，复习和查概念时直接打开本文件，无需翻聊天记录。以后每天学新知识点都会同步追加到这里。

---

## Day 1（2026-12-15）：测试流程 + 等价类/边界值 + MySQL 单表查询

### 1. 软件测试 7 步标准流程
`需求评审 → 测试计划 → 编写与评审用例 → 冒烟测试 → 系统/功能测试 → 缺陷闭环与回归测试 → 测试报告与上线`
- **冒烟测试（Smoke Test）**：时机在**开发刚提测、正式全面测试之前**；目的是**准入把关**，花几分钟先测核心主流程，不通直接打回。
- **回归测试（Regression Test）**：时机在**开发修复 Bug 后或上线前**；目的除了**验证原 Bug 已修好**，更核心是**确认修改代码没有把周边原本正常的功能改坏**。

### 2. 用例设计前 2 大方法（专测单个输入项）
- **等价类划分**：把输入按规则分成**有效等价类**（合法数据）和**无效等价类**（非法数据），每类挑 1 个代表值即可；测无效等价类时**一次只触发一个非法条件**，避免互相干扰。
- **边界值分析**：专盯范围边缘 `±1` 错误（`>` 写成 `>=`）。
  - **上点**：边界本身（如 `[1, 100000]` 中的 `1`、`100000`）
  - **离点**：紧挨边界跨出去的点（如 `0`、`100001`，也可补充有效内侧 `2`、`99999`）
  - **内点**：范围中间正常值（如 `50000`）

### 3. MySQL 单表查询速查表
| 关键字 / 语法 | 作用 | 示例 |
| :--- | :--- | :--- |
| `SELECT ... FROM ...` | 查指定列（全列写 `*`，`*` 与列名二选一） | `SELECT id, name, price FROM assets;` |
| `DISTINCT` | 结果去重 | `SELECT DISTINCT department FROM assets;` |
| `WHERE` / `AND` / `OR` | 分组前筛选单行（同层只能写 1 个 `WHERE`） | `SELECT * FROM assets WHERE category = 'Laptop' AND price > 5000;` |
| `IN (...)` | 匹配列表任意值（**英文逗号隔开，非 `or`**） | `SELECT name, status FROM assets WHERE status IN ('Ready', 'Broken');` |
| `BETWEEN a AND b` | 闭区间范围（含 `a` 和 `b`） | `SELECT * FROM assets WHERE price BETWEEN 5000 AND 12000;` |
| `LIKE` | 模糊匹配（`%` 任意多字符，`_` 单字符） | `SELECT * FROM assets WHERE name LIKE 'ThinkPad%';` |
| `IS NULL` / `IS NOT NULL` | 判空（**不能写 `= NULL` 或 `!= NULL`**） | `SELECT * FROM assets WHERE assigned_to IS NULL;` |
| `ORDER BY ... ASC/DESC` | 升序（默认）/ 降序排序 | `SELECT name, price FROM assets ORDER BY price DESC;` |
| `LIMIT n` / `LIMIT m, n` | 限制返回条数 / 分页 | `SELECT name, price FROM assets ORDER BY price DESC LIMIT 3;` |
| `COUNT()` / `SUM()` / `AVG()` / `MAX()` / `MIN()` | 计数 / 求和 / 均值 / 最大 / 最小 | `SELECT COUNT(*) AS total, SUM(price) AS total_price FROM assets;` |
| `GROUP BY` | 按列分组统计（见“每个/各”必写） | `SELECT department, COUNT(*) FROM assets GROUP BY department;` |
| `HAVING` | **分组后**过滤整组结果（可写聚合函数） | `SELECT category, COUNT(*) AS cnt FROM assets GROUP BY category HAVING cnt > 5;` |

- **书写顺序**：`SELECT` → `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `ORDER BY` → `LIMIT`
- **逻辑执行顺序**：`FROM / JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`
- **`WHERE` vs `HAVING`**：`WHERE` 分组前滤单行（不能用聚合函数与 `SELECT` 别名）；`HAVING` 分组后滤整组（没分组绝不写 `HAVING`）。
- **`COUNT(*)` vs `COUNT(字段名)`**：`COUNT(*)` 统计所有行（含 `NULL`）；`COUNT(assigned_to)` 忽略 `NULL`。
- **`AVG()` 坑点**：`AVG(col)` 默认跳过 `NULL` 不计入分母；若空值按 0 摊入总数，写 `AVG(IFNULL(col, 0))`。

---

## Day 2（2026-12-16）：判定表/场景法 + MySQL 多表联查与子查询

### 1. 用例设计后 2 大方法
- **判定表法（Decision Table）**：专治**多条件排列组合**（出现“如果…并且…或者…否则…”时，列出条件真值表，每列对应 1 条用例）。
- **场景法（Scenario Method）**：专治**跨页面多步骤业务流**——拆成 **基本流**（正常主干道）+ **备选流**（中途异常、取消、断网、状态变更、并发操作同一对象）。
- **4 大方法一句话分工**：单输入项用 **等价类 + 边界值**；多条件组合用 **判定表**；多步骤业务流用 **场景法**。

### 2. MySQL 多表联查与子查询速查表
假设 `assets`（别名 `a`）：`id, name, category_id, price, assigned_to`；`users`（别名 `u`）：`id, username, department`。

| 类型 | 大白话作用 | 标准语法示例 |
| :--- | :--- | :--- |
| **`INNER JOIN ... ON`** | **只要两表交集**（匹配不上的直接丢掉） | `SELECT a.name, u.username FROM assets a INNER JOIN users u ON a.assigned_to = u.id;` |
| **`LEFT JOIN ... ON`** | **左表全保留**，右表配不上自动补 `NULL` | `SELECT a.name, u.username FROM assets a LEFT JOIN users u ON a.assigned_to = u.id;` |
| **反查缺失数据**（`LEFT JOIN + IS NULL`） | 找出“左表有、右表没有”的记录（用**右表主键 `id`** 判空最稳） | `SELECT u.id, u.username FROM users u LEFT JOIN assets a ON u.id = a.assigned_to WHERE a.id IS NULL;` |
| **标量子查询**（返回 1 个值） | 括号里先算 1 个值（如平均价），外层做 `>` / `=` 比较 | `SELECT asset_tag, name, purchase_cost FROM assets WHERE deleted_at IS NULL AND purchase_cost > (SELECT AVG(purchase_cost) FROM assets WHERE deleted_at IS NULL);` |
| **列表子查询**（`IN`） | 括号里先查出一串 ID，外层用 `IN` 匹配 | `SELECT name, price FROM assets WHERE category_id IN (SELECT id FROM categories WHERE cat_name = 'Laptop');` |

- **多表联查 4 条铁律**：
  1. `ON` 找关联看业务编号而非名字相同：**子表 `*_id` / `assigned_to` 连主表 `id`**；
  2. **`LEFT JOIN` 的 `ON ... AND` vs `WHERE`**：筛右表同时保左表全量，右表条件必须放 **`ON ... AND`**；放 `WHERE` 会把未匹配的 `NULL` 行滤掉，退化成 `INNER JOIN`；
  3. **`LEFT JOIN` 分组计数**：统计左表每人匹配到多少条右表记录，必须用 **`COUNT(右表.id)`**（不能用 `COUNT(*)`，否则 0 会变 1）；
  4. **单引号口诀**：表名/列名不加、纯数字不加、**具体文字必加英文单引号 `''`**。

---

## Day 3（2026-12-17）：进阶设计法 + HTTP/数据库三键 + Linux 20 命令 + Python 第 1 课

### 1. 2 个进阶用例设计思维
- **状态转换法（State Transition）**：画清对象状态节点与流转箭头，**专测不合法的状态跳转**（如 `Pending` → 借出、`Deployed` → 直接删除）。
- **错误推测法（Error Guessing）**：凭经验专拿最易漏校验的脏数据砸系统（重复唯一键+空格、负数/超极限金额、超长字符、`<script>` XSS、双标签页并发抢占）。

### 2. HTTP 状态码高频辨析
- 大类口诀：`2xx` 成功、`3xx` 跳转（如 `302` 重定向）、`4xx` 客户端问题（`400`/`422` 校验失败、`404` 路径不存在）、`5xx` 服务端问题。
- **`401` vs `403`**：
  - `401 Unauthorized`：**未认证**（没登录、没带 Token 或 Token 过期）；
  - `403 Forbidden`：**无权限**（已登录，但角色级别不够，如普通员工访问管理员接口）。
- **`500` vs `502` vs `504`**（浏览器 → Nginx 网关 → 后端应用）：
  - `500 Internal Server Error`：后端代码内部报错/抛未捕获异常 → 查应用日志（如 `laravel.log`）；
  - `502 Bad Gateway`：网关连不上后端（后端进程挂了/OOM/未启动） → `ps` 查进程与容器状态；
  - `504 Gateway Timeout`：后端活着但响应超时（慢 SQL / 死锁 / 下游卡死） → 查慢查询与耗时链路。

### 3. 数据库 3 大核心键
- **主键（PK）**：唯一 + 绝不能为 `NULL`，每表仅 1 个（如 `assets.id`）。
- **唯一键（UK）**：整列不重复（如 `assets.asset_tag`、`users.username`）；若库表**未建唯一键**，并发重复写入不会报 500，而是**静默写入重复脏数据**。
- **外键（FK）**：指向另一张表主键维护关联；开源/互联网系统常在代码层维护**逻辑外键**（Navicat 外键页签为空，去「设计表 → 索引」看 `*_id`）。

### 4. Linux 高频 20 命令四组速查表
- **第 1 组·进程管理（2 个）**：`ps`（`ps -ef` / `ps aux` 查进程 PID）、`kill`（`kill -9 <PID>` 强杀进程）。
- **第 2 组·文件与日志统计（9 个）**：`cd`（切目录）、`ls`（`ls -la` 看权限大小）、`cat`（看小文件全文）、`tail`（`tail -n 50` / **`tail -f` 实时追日志**）、`grep`（`grep -i "error"` 搜关键字）、`wc`（`wc -l` 统计行数，常接管道 `|`）、`du`（`du -sh *` 看目录/文件占用）、`echo`（打印/写入测试内容）、`find`（`find /var -name "*.log"` 查找文件）。
- **第 3 组·网络排查（4 个）**：`ping`（测连通与延迟）、`curl`（`curl -I` / `curl -v` 命令行发 HTTP 请求与测端口）、`telnet`（`telnet host port` 测端口通不通）、`netstat`（`netstat -tunlp` 查监听端口与占用进程）。
- **第 4 组·资源与基础操作（5 个）**：`df`（`df -h` 查磁盘剩余空间）、`free`（`free -h` / `free -m` 查内存）、`chmod`（`chmod +x` / `755` 改权限）、`tar`（`tar -czvf` 压缩 / `tar -xzvf` 解压）、`vim`（`i` 编辑 → `Esc` 退出编辑 → `:wq` 保存退出 / `:q!` 强退）。
- *(容器排错提示：精简版 Docker 镜像常缺 `ping`/`telnet`/`netstat`/`vim`，可切本机 WSL 练习或用 `curl -v` 替代测端口。)*

### 5. 测试向 Python 补底第 1 课：JSON / 字典 / 列表嵌套解析
```python
resp = {
    "total": 2,
    "rows": [
        {"id": 1, "asset_tag": "ASSET-001", "status_label": {"id": 2, "name": "Ready to Deploy"}, "assigned_to": {"id": 2, "username": "staff01"}},
        {"id": 2, "asset_tag": "ASSET-002", "status_label": {"id": 1, "name": "Pending"}, "assigned_to": None}
    ]
}
```
1. **层层取值**：`resp["rows"][0]["status_label"]["name"]` → `"Ready to Deploy"`（列表下标从 `0` 开始）。
2. **安全取值与判空**：键可能缺失用 `.get("key", 默认值)` 防 `KeyError`；值为 `None` 时必须先 `if item["assigned_to"] is not None:` 再取下层键，否则报 `TypeError`。
3. **遍历列表**：`for item in resp["rows"]: ...`
4. **JSON 互转**：`import json`；字符串转字典 `json.loads(s)`，字典转字符串 `json.dumps(d, ensure_ascii=False)`。

---

## Day 4（2026-12-18）：Linux 后 9 命令实操细节补充

### 1. 网络排查（4 个）核心参数
- **`ping -c N <host>`**：Linux 默认无限发包，必须加 `-c 次数` 或 `Ctrl+C` 停止。
- **`curl -I <url>` / `curl -v <url>`**：`-I` 仅看响应头与 HTTP 状态码；`-v` 显示完整 TCP 握手与请求/响应头（精简容器缺 `telnet` 时可直接用 `curl -v` 测端口连通性）。
- **`telnet <host> <port>`**：测目标端口是否开放（出现 `Connected` 即通；退出按 `Ctrl+]` 再输 `quit`）。
- **`netstat -tunlp`（现代替代 `ss -tunlp`）**：查监听端口与进程（`-t` TCP、`-u` UDP、`-n` 数字显示、`-l` 监听中、`-p` 显示 PID，常需 `sudo`）。

### 2. 资源与基础操作（5 个）核心参数
- **`df -h`**：查磁盘分区剩余空间（定位日志打满磁盘引发的 `500`）。
- **`free -h` / `free -m`**：查内存占用，重点看 `available` 剩余可用内存（排查 OOM 导致的 `502`）。
- **`chmod` 权限数字口诀**：`r(读)=4`、`w(写)=2`、`x(执行)=1`。例如 `755` = 所有者 `rwx(7)`、同组 `r-x(5)`、其他人 `r-x(5)`；加执行权限可简写 `chmod +x <file>`。
- **`tar` 打包压缩与解压**：`tar -czvf 包名.tar.gz 源路径`（打包压缩）、`tar -xzvf 包名.tar.gz`（解压）；`-c` 创建、`-x` 解压、`-z` gzip、`-v` 显示过程、`-f` 指定文件名（放最后）。
- **`vim` 最简闭环**：`i` 进入编辑模式 → 修改内容 → `Esc` 退回命令模式 → `:wq` 保存退出 / `:q!` 不保存强退。

### 3. MySQL 引号使用 4 条铁律（补记）
- **英文单引号 `''`**：查具体内容值——**字符串文字**（`'Pending'`）、**日期时间**（`'2029-01-01'`）。
- **啥都不加**：**数字**（`100`、`12.35`）、**`NULL`**、**普通英文表名/列名/关键字**。
- **反引号 `` ` ``**：**中文别名、带空格的别名**，或与关键字冲突的字段名（如 `` AS `资产数量` ``）。
- **双引号 `""`**：MySQL 日常查询**基本不用**（部分严格 SQL 模式下双引号表示标识符而非字符串，容易踩坑）。

---

## Day 5（2026-12-19）：测试向 Python 补底第 2 课——函数封装与异常处理

### 1. 函数定义与调用（对比 C++ 速通）
```python
# 用 def 声明函数，无需写参数/返回值类型，靠缩进（4 空格）划分代码块，支持默认参数
def check_asset_valid(asset, min_cost=0.0):
    if asset.get("asset_tag") is None:
        return False
    cost = float(asset.get("purchase_cost", 0))
    return cost >= min_cost
```
- **自动化测试用途**：把重复的接口校验、数据库查询、字段提取封装成工具函数，供多个 `pytest` 用例复用。

### 2. `try / except` 异常处理（等价于 C++ `try / catch`）
```python
def parse_cost(raw_cost):
    try:
        return float(raw_cost)          # 尝试把字符串金额转为浮点数
    except (ValueError, TypeError):     # 捕获格式非法（如 "abc"）或 None 报错
        return None
```
- **自动化测试高频异常**：`KeyError`（字典缺键）、`TypeError`（对 `None` 做下标/类型转换）、`ValueError`（如 `float("abc")` 或非法 JSON）、`requests.exceptions.Timeout`（接口超时）。
- **原则**：只捕获**预期可能发生的异常类型**，不要滥用裸 `except:` 掩盖真正的脚本 Bug。

---

## Day 6～Day 7（2026-12-20 ～ 2026-12-21）：API 鉴权机制（八股）+ `requests` 基础 + Postman/Newman 工程化

### 1. 随堂八股：Cookie vs Session vs Token vs JWT（高频必背）
| 机制 | 存在哪 / 怎么传 | 服务端是否有状态 | 实测关联与核心特点 |
| :--- | :--- | :--- | :--- |
| **Cookie** | 存在浏览器本地；**同源请求自动携带** | 仅客户端载体 | Day 2 同浏览器多标签页共享 Cookie 导致“假越权”，需用无痕窗口隔离 |
| **Session** | 存在服务端内存 / Redis / DB；浏览器只存 `session_id` Cookie | **有状态**（踢下线容易，集群需共享 Redis） | Snipe-IT Web 端登录态管理；未登录常 `302` 重定向至登录页 |
| **Token（随机串）** | 客户端主动放请求头 `Authorization: Bearer <token>` | **有状态**（服务端查库/缓存校验） | 删除/吊销记录即可立刻失效 |
| **JWT**（`Header.Payload.Signature`） | 客户端主动放 `Authorization: Bearer <jwt>` | **无状态**（靠服务端密钥验签名 + `exp` 过期时间；Passport/Sanctum 常叠加 DB 吊销表） | Day 6/7 Snipe-IT API；`Payload` 只是 **Base64Url 编码（非加密）**，不可放敏感明文；防篡改靠 `Signature`（改错 1 字符即 `401`） |

- **JWT 主动失效 3 招（面试高频追问）**：① 服务端 Redis 维护失效黑名单（存 `jti` 至过期自动清除）；② 缩短 `Access Token` 有效期（15～30 min）+ `Refresh Token` 续期；③ 签发绑定密码哈希/版本号，改密码后旧 Token 全部作废。
- **鉴权测试核心点**：无 Token / 伪造篡改 / 过期 / 退出或改密后重放旧 Token（验 `401`）；低权限 Token 调高权限接口（垂直越权 `403`）；同级 Token 改 ID 查他人资源（水平越权 `403`）；检查默认有效期是否过长（如 Snipe-IT 普通员工默认 20 年有效期风险）。

### 2. Snipe-IT API 错误结构与 Postman/Newman 脱敏规范
- **3 类响应结构必须分开断言**：
  1. 未认证 / 篡改 Token：HTTP `401` + `{"error": "未授权或无访问权限。"}`（须带 `Accept: application/json`，否则 Laravel 返回 `302` 登录页）；
  2. 低权限垂直越权：HTTP `403` + `{"message": "This action is unauthorized."}`；
  3. 业务规则拦截：**HTTP `200 OK` 假象** + `{"status": "error", "messages": ...}`（严禁只断言 HTTP `200`）。
- **脱敏铁律**：Postman 环境变量敏感项（`admin_token`）的 `Initial Value` 留空再导出模板，Newman 跑批时通过 `--env-var "admin_token=..."` 动态注入。

### 3. Python `requests` 接口断言最小模板
```python
import os
import requests

token = os.getenv("SNIPEIT_TOKEN")  # 从环境变量读密钥，防明文提交 Git
headers = {"Accept": "application/json", "Authorization": f"Bearer {token}"}

# GET 查询参数用 params=，POST JSON 体用 json=，务必带 timeout
resp = requests.get("http://localhost:8000/api/v1/hardware", headers=headers, params={"limit": 5}, timeout=5)
data = resp.json()  # 反序列化为 Python dict

assert resp.status_code == 200
assert "total" in data and isinstance(data["rows"], list)
```

---

## Day 8（2026-12-22）：Python 日志解析计数 + CSV 导入安全 + 前后端 Bug 定界

### 1. Python 大日志解析与 `dict` 计数（测试笔试高频模板）
```python
error_counts = {}
with open(log_path, "r", encoding="utf-8") as f:          # 逐行流式读取，防大文件撑爆内存
    for line in f:
        if ".ERROR:" in line:                             # 精准匹配主报错行，避开堆栈行误算
            msg = line.split(".ERROR:", 1)[1].strip()     # 只切 1 刀取右半边，去首尾空格换行
            error_counts[msg] = error_counts.get(msg, 0) + 1  # key=报错文本, value=出现次数

top_errors = sorted(error_counts.items(), key=lambda x: x[1], reverse=True)
```
- **`KeyError` 避坑**：`msg` 是 `key`（报错文本），出现次数是 `value`。第一次遇到新 `msg` 时字典里还没有这个 `key`，直接写 `error_counts[msg] + 1` 会报 **`KeyError`**；用 `error_counts.get(msg, 0)` 表示“找不到该 `key` 就先返回默认值 `0`”，再 `+ 1` 写回。

### 2. MySQL 细节补记（Day 8 错题沉淀）
- **函数与左括号必须紧贴**：默认未开 `IGNORE_SPACE` 时，必须写 `COUNT(assets.id)`，写成 `count (assets.id)` 会直接报错。
- **`IS` vs `IN`**：`IS` 只用于判空（`IS NULL` / `IS NOT NULL`）或布尔值；匹配多个候选值列表必须用 **`IN ('A', 'B')`**。

### 3. 批量 CSV 导入器高频测试点
- 校验一致性（与单条表单对比）：重复唯一键、缺必填项、负数金额、**非数字文本金额（如 `abc` 防静默置空 `NULL`）**、超长无空格字符串（防前端报错表横向溢出）；
- 接口状态码规范：业务校验失败应返回 `422`/`400`（或带明细的 `200`），不应炸 `500`；
- **CSV 公式注入（CSV Injection）**：输入 `=1+1`、`=SUM(1,2)` 等以 `=`/`+`/`-`/`@` 开头的文本，**用纯文本编辑器检查导出 CSV**，确认是否已前置单引号（如 `'=1+1`）中和转义。

### 4. 随堂八股：前后端 Bug 定界全链路
- **快速定位步骤（先懂原理）**：页面操作当成餐馆点单——前端是点菜平板、F12 抓到的请求/响应是菜单与小票、后端+数据库是后厨与账本；抓包一眼定归属。
- **稍专业口语表述（面试直接用）**：
  > “定位前后端 Bug 核心是**抓包看接口、查库验落库、看日志定根因**：先打开 F12 看有没有发出请求、请求 URL 和参数对不对，没发请求或传参错误一般先查前端；如果请求参数正确，但响应状态码异常（比如校验失败返回 `500`）或数据与业务规则不符，再结合数据库核对落库字段，就能定界为后端问题，`5xx` 时还会查服务端日志（如 `laravel.log`）附带异常堆栈；如果接口返回的 JSON 正确，但页面错乱、样式溢出（例如长文本撑破表格）或提示缺失，则属于前端展示与交互问题。”

---

## Day 9（2026-12-23）：MySQL `CASE WHEN` + Python `pymysql` + 幂等/弱网八股 + `SnipeClient` 预习

### 1. MySQL 新梯度：`CASE WHEN` 条件分组统计
```sql
SELECT
    models.name AS `型号名称`,
    COUNT(assets.id) AS `资产总数`,
    SUM(CASE WHEN assets.assigned_to IS NOT NULL THEN 1 ELSE 0 END) AS `已借出数`,
    SUM(CASE WHEN assets.purchase_cost >= 5000 THEN 1 ELSE 0 END) AS `高价资产数`
FROM models
LEFT JOIN assets
    ON models.id = assets.model_id AND assets.deleted_at IS NULL
WHERE models.deleted_at IS NULL
GROUP BY models.id, models.name
ORDER BY `资产总数` DESC;
```
- **避坑要点**：① `SUM(CASE WHEN 条件 THEN 1 ELSE 0 END)` 是完整的一列统计表达式，**必须放在 `SELECT` 里**，不能放进 `GROUP BY` 下方；② `HAVING` 过滤的是聚合后的整组，判断单行条件（如单台价格 `>= 5000`）必须用 `CASE WHEN`；③ `SUM(` / `COUNT(` 左括号紧贴函数名无空格；④ `LEFT JOIN` 计数用 `COUNT(右表.id)`，不可用 `COUNT(*)`。
- **稍专业口语表述（面试直接用）**：
  > “当需要在同一次分组聚合中同时统计多个不同条件的指标时，不能直接用 `WHERE` 过滤，因为 `WHERE` 会在分组前剔除不满足条件的行，影响其他统计列。标准做法是用 `CASE WHEN` 配合聚合函数做条件统计，例如 `SUM(CASE WHEN 条件 THEN 1 ELSE 0 END)`：先在行级对每条记录做条件判断并返回标记值，再由外层聚合函数按分组汇总，一次表扫描即可产出多维度统计结果。”

### 2. Python `pymysql` 直连查库标准模板（接口自动化验库底座）
```python
import os
import pymysql

def get_asset_by_tag(asset_tag):
    conn = pymysql.connect(
        host="127.0.0.1", port=13306,
        user=os.getenv("SNIPEIT_DB_USER", "snipeit"),
        password=os.getenv("SNIPEIT_DB_PASS", ""),
        database=os.getenv("SNIPEIT_DB_NAME", "snipeit"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,  # 每行自动映射为 dict，按列名取值
    )
    try:
        with conn.cursor() as cursor:
            sql = "SELECT id, asset_tag, purchase_cost FROM assets WHERE asset_tag = %s AND deleted_at IS NULL"
            cursor.execute(sql, (asset_tag,))    # 参数化查询防注入；单元素元组必须带逗号
            return cursor.fetchone()             # 单行返回 dict 或 None；fetchall() 返回 list[dict] 或 []
    finally:
        conn.close()                             # 异常时也能确保释放连接，防连接泄漏
```
- **稍专业口语表述（面试直接用）**：
  > “在接口自动化中，我用 `pymysql` 建立数据库连接并配置 `DictCursor`，将查库结果直接映射为以字段名为键的字典（`fetchone()` 返回 `dict` 或 `None`，`fetchall()` 返回 `list[dict]`），方便与接口响应做字段级核对。执行 SQL 时统一用 `%s` 占位符传参避免拼接风险，并用 `try...finally` 释放连接防止连接泄漏。”

### 3. 随堂八股：接口幂等性、防重放与弱网测试点
- **核心区分**：`GET` / `PUT` / `DELETE` 语义天然幂等，`POST`（新增、下单、扣款）天然非幂等；幂等看**最终数据与状态副作用是否只有一次**，不要求每次返回文案完全一致。
- **反驳“前端置灰防重复支付”的完整答题结构**：
  1. **先肯定再补风险**：前端置灰能防普通用户手抖，是必要的第一道体验防线，但单靠前端兜不住；
  2. **3 类打穿前端的场景**：① 弱网超时引发客户端/网关自动重试；② 用户开双标签页或手机+电脑同时点同一笔订单支付；③ 绕过前端通过抓包/Postman/脚本并发重放；
  3. **测试验证动作**：Postman 重放 + 并发请求调支付接口，随后查库核对 **3 项**——支付流水表仅 1 条成功记录、账户余额仅扣 1 次、订单状态仅流转 1 次；
  4. **后端兜底方案**：唯一请求标识（`Idempotency-Key`）+ Redis 防重放，叠加数据库**订单号唯一索引 / 乐观锁状态机更新**（`WHERE id=? AND status='UNPAID'`）做最终硬兜底。
- **稍专业口语表述（面试直接用）**：
  > “接口幂等性是指同一个请求执行一次和重复执行多次，对系统数据和业务状态产生的最终影响保持一致。`POST` 写接口天然非幂等，测试时我不会只测前端按钮防连点，而是会结合抓包重放、并发请求以及模拟弱网超时重试来验证，并查库核对是否产生重复记录或脏状态。后端通常通过 `Idempotency-Key` 配合 Redis 防重放，以及数据库唯一约束或乐观锁状态机来兜底。”

### 4. Python 面向对象 `SnipeClient` 封装预习（待 Day 10 实敲）
- `__init__(self, base_url, token, timeout=5)` 初始化时把公共配置挂在 `self` 上，并通过 `self.session = requests.Session()` + `self.session.headers.update(...)` 统一复用 TCP 连接与公共请求头（`Accept`、`Authorization`），消除用例层重复拼接 URL 和请求头的冗余代码，实现接口调用与测试断言解耦。

---

## Day 10（2026-12-24）：接口自动化大局地图 + `pytest`/`fixture` 基础 + SQL 两条防错铁律

### 1. 接口自动化工具映射大局地图（一眼看懂各脚本分工）
| 手工测试工具 | 对应的 Python 自动化模块 | 核心职责（1 句话） |
| :--- | :--- | :--- |
| **Navicat** | `pymysql`（`day9_db_check.py`） | 代码直连 MariaDB（`13306`），跑参数化 SQL 查库核对落库结果 |
| **Postman** | `requests` + `SnipeClient`（`day9_snipe_client.py`） | 代码带 `Bearer Token` 给 Snipe-IT（`8000`）发接口请求并拿响应 JSON |
| **Postman 文件夹公共鉴权** | `requests.Session()` + `.headers.update(...)` | 配一次公共请求头，后续所有 `.get`/`.post`/`.delete` 自动携带，不用重复传 `headers` |
| **手工逐条执行 & 写测试结果** | `pytest`（`test_*.py` / `def test_*()`） | 自动发现并隔离执行所有 `test_` 用例，单条挂不影响后续，自动出失败对比和汇总成绩单 |
| **考前统一发工具箱** | `@pytest.fixture` | 统一准备好公共对象（如 `client` / 数据库连接），用例把 fixture 名写进参数即可自动注入复用 |

- **常用响应解析速记**：
  - `data = resp.json()`：把接口返回的 JSON 文本转成 Python 字典（`dict`）；
  - `isinstance(data.get("rows"), list)`：检查从字典取出来的 `"rows"` 是不是列表（`list`），防接口异常返回 `None`/字符串导致报错；
  - `self.session.get(...)` / `.post(...)` / `.delete(...)`：切换 HTTP 方法只需改方法名（如 `get_asset` → `delete_asset`）。

### 2. `pytest` 与 `fixture` 稍专业口语表述（面试直接用）
> “`pytest` 是 Python 主流的自动化测试框架，它能自动发现以 `test_` 开头的文件和函数并独立执行，单条用例失败不会阻断后续用例，且会输出详细的断言对比和汇总结果。`fixture` 是 `pytest` 的前置后置管理机制：通过 `@pytest.fixture` 封装公共对象（如带鉴权的接口客户端或数据库连接），测试用例只需把 `fixture` 名称作为参数声明就能自动注入复用，减少重复初始化代码。”

### 3. SQL 两条防错死口诀（Day 10 错题沉淀）
1. **`CASE WHEN` vs `HAVING` 一刀切**：
   - 题干说 **“其中 XX 条件的台数”**（如“其中价格 `>= 3000` 的台数”）→ 是给结果表**多加一列数字**，不能删行，必须放 `SELECT` 的 **`SUM(CASE WHEN ... THEN 1 ELSE 0 END)`**；
   - 题干说 **“只保留总台数 `>= 2` 的组”** → 是**删掉不达标的整行分组**，这才是 **`HAVING`**。
2. **`WHERE` 永远不能直接写聚合函数**：
   - `WHERE` 在分组聚合前逐行过滤，此时 `AVG`/`SUM`/`COUNT` 尚未算出；要比较“采购价 > 全表均值”，必须单开一对独立括号写标量子查询：`AND purchase_cost > (SELECT AVG(IFNULL(purchase_cost, 0)) FROM assets WHERE deleted_at IS NULL)`，且绝不塞进其他表的子查询里。

---

## Day 10 晚间抢跑 / Day 11 P1（2026-12-24 晚）：`pytest` 分层工程骨架核心考点

### 1. 四层目录职责分工（`03-api-and-ai-tests/pytest-scripts/framework/`）
- `api_client.py`（接口封装层）：代码版 Postman，只管发 HTTP 请求，不写 `assert`；
- `db_util.py`（数据校验层）：代码版 Navicat，直连 MariaDB 查库；
- `conftest.py`（共享夹具层）：无需 `import` 自动生效，统一管理公共工具箱与数据造删；
- `test_*.py`（用例层）：专注业务流编排与接口/数据库双端断言。

### 2. 4 个面试必考 `pytest` 与数据库联动原理（含稍专业口语）
1. **`conftest.py` + `yield` + `try...finally`（异常安全清理脏数据）**：
   > “`conftest.py` 是 `pytest` 的共享夹具文件，无需导入即可按参数名自动注入。对于写接口测试，我在夹具里用 `yield` 配合 `try...finally` 拆分前置造数（Setup）和后置清理（Teardown）：即使测试用例中途断言失败，框架依然会执行 `yield` 后的清理逻辑删除临时测试数据，保证用例独立性和环境干净。”
2. **`scope="session"` vs `scope="function"`**：
   > “无状态或只读复用的公共资源（如鉴权客户端 `admin_client`、数据库连接 `db`）用 `session` 级别全场共享提升效率；会被用例修改状态的测试数据（如临时创建的 `temp_asset`）必须用 `function` 级别，确保每条用例独享隔离数据，避免互相污染。”
3. **`@pytest.mark.parametrize`（数据驱动 DDT）**：
   > “通过 `@pytest.mark.parametrize` 把测试数据与校验逻辑解耦，用同一套断言模板批量覆盖多个等价类、边界值或业务拦截场景；每组参数会被拆成独立用例执行与汇报，新增场景只需追加一行测试数据。”
4. **`pymysql` 连接开启 `autocommit=True`（防 InnoDB 快照假失败）**：
   > “MySQL InnoDB 默认的事务隔离级别是可重复读（`REPEATABLE READ`），同一数据库连接如果在未提交事务里多次 `SELECT`，看到的始终是首次查询时的旧快照。自动化查库工具开启 `autocommit=True`，可确保每次查询都读到被测接口刚刚提交的最新落库结果，避免快照缓存导致假失败。”

### 3. AI 用例纠偏典型反例（防“HTTP 200 假通过”）
- **坏代码（AI 常见偷懒写法）**：对 Snipe-IT 强借 `Pending` 资产只写 `assert resp.status_code == 200`。
- **2 大致命漏洞**：① 业务校验拦截不是 `5xx`，Snipe-IT 实际返回 HTTP `200` + `status: "error"`，只判 `200` 会导致哪怕后端拦截失效违规借出成功，用例也依然亮绿灯假通过；② 漏查数据库 `assigned_to is None`，无法防止“嘴上报错、背地落库”。
- **防御细节**：查库后先写 `assert row is not None` 再访问 `row["purchase_cost"]`，避免 `None` 下标报 `TypeError`。

---

## Day 11（2026-12-25）：MySQL 索引原理、`EXPLAIN` 与 6 大索引失效速查

### 1. 4 个核心索引概念（绑定 `assets` 表）
- **聚簇索引（主键 `id`）**：B+ 树叶子节点直接存整行完整数据，按 `WHERE id = 12` 查找无需二次翻查。
- **二级索引（普通索引，如 `idx_tag (asset_tag)`）**：叶子节点只存 **`(索引列值, 主键 id)`**，不存整行数据。
- **回表**：通过二级索引找到主键 `id` 后，若 `SELECT` 包含索引里没有的列（如 `purchase_cost`、`*`），需再拿主键 `id` 回到聚簇索引取整行。
- **覆盖索引（死绑定关系）**：**不需要回表 = 命中覆盖索引 = `EXPLAIN` 的 `Extra` 显示 `Using index`**（例如 `idx_tag (asset_tag)` 已含 `asset_tag` 与主键 `id`，`SELECT id, asset_tag WHERE asset_tag LIKE 'ASSET-%'` 无需回表）。

### 2. `EXPLAIN` 必看 4 列
| 列名 | 作用 | 关键取值 |
| :--- | :--- | :--- |
| **`type`** | 访问效率（快 → 慢） | `const` > `eq_ref` > `ref` > `range` > `index` > **`ALL`（全表扫描，大表红线）** |
| **`key`** | 实际命中的索引 | `NULL` 表示未走索引或索引失效 |
| **`rows`** | 预估扫描行数 | 越小越好 |
| **`Extra`** | 额外执行信息 | `Using index`（覆盖索引免回表，极好）；`Using filesort` / `Using temporary`（额外排序/临时表，警报） |

### 3. 6 大高频索引失效场景
1. **左模糊 `LIKE '%xxx'`**（失效 `ALL`）；右模糊 `LIKE 'ASSET-%'` 走 `range` 有效；
2. **对索引列用函数或运算**（如 `YEAR(purchase_date) = 2026`、`id + 1 = 13`）；
3. **隐式类型转换**：`varchar` 字符串列漏加单引号（如 `WHERE asset_tag = 202601`）触发隐式转换导致失效；*(反过来 `INT` 列加单引号 `id = '12'` 只转右边常量，索引不失效)*；
4. **联合索引违背最左前缀原则**：联合索引 `(model_id, status_id)` 跳过最左列直接查 `WHERE status_id = 2` → **不走索引**；查 `model_id` 或 `model_id + status_id` 才走索引；
5. **`OR` 连接未建索引的列**（如 `WHERE id = 12 OR notes = 'abc'`）；
6. **`!=` / `NOT IN` 或扫描比例过高**（或极小表如十几行）：优化器成本评估认为全表扫描更快。

### 4. 稍专业口语表述（面试直接用）
> “分析慢 SQL 时，我会在查询前加 `EXPLAIN` 看执行计划，重点盯 `type`、`key`、`rows` 和 `Extra` 四列：`type` 最好能达到 `const`、`ref` 或 `range`，大表出现 `ALL` 全表扫描需要重点优化；`key` 确认实际命中的索引；`Extra` 出现 `Using index` 说明命中覆盖索引免去了回表查询，性能最好，而 `Using filesort` 或 `Using temporary` 说明排序或分组未走索引。评审 SQL 时会重点防 `LIKE '%xxx'` 左模糊、索引列函数/运算、字符串列漏引号引发的隐式类型转换、联合索引违背最左前缀原则以及 `OR` 混入无索引列。”


---

## Day 12（2026-12-26）：pytest 补充八股 + MySQL 事务 ACID 与隔离级别 + 用例设计 8 维骨架

### 1. pytest 标记、筛选运行、失败重跑与接口关联
- **自定义标记 `@pytest.mark.标签` + `-m`**：在用例上贴标签（并在 `pytest.ini` 的 `markers` 注册防警告），运行 `pytest -m smoke` 只跑冒烟用例，支持 `-m "smoke and not slow"`。
- **按关键词筛选 `-k`**：`pytest -k "401"` 按文件名/类名/函数名模糊匹配。口诀：**`-m` 按贴纸（mark）筛，`-k` 按名字（keyword）筛**。
- **`skip`/`skipif` vs `xfail`**：
  - `skip`/`skipif`：环境或前置条件不满足时直接跳过不跑（如 `conftest.py` 未配员工 Token 时 `pytest.skip(...)`）；
  - `xfail`：标记已知未修复的 Bug（如 `@pytest.mark.xfail(reason="BUG-002待修复")`），用例**仍会执行**——挂了显示 `xfailed` 不把构建染红，开发修好后变成 `xpassed` 自动提醒验收。
- **失败重跑（概念）**：装插件 `pytest-rerunfailures`，加 `--reruns 2 --reruns-delay 1` 应对偶发网络抖动；**红线：绝不能用重跑掩盖偶现 Bug**。
- **接口关联与 fixture vs 全局变量**：
  - 同条流内用局部变量传上游返回值（如 `asset_id`）；跨用例公共前置（token、临时资产）抽进 `fixture` 通过 `return`/`yield` 注入；
  - 不用全局变量的原因：① 用例间强耦合、顺序依赖（单跑下游用例或上游失败直接雪崩）；② 并发互相污染数据；③ 无法配合 `yield` 自动清理脏数据。
- **稍专业口语表述（面试直接用）**：
  > “在 pytest 中，我常用 `@pytest.mark` 给用例打冒烟、回归等标签，用 `-m` 分批执行、`-k` 按名称调试；环境不满足用 `skip/skipif`，已知未修复缺陷用 `xfail` 持续跟踪又不污染构建；偶发网络抖动可用 `pytest-rerunfailures` 做有限次重试。接口关联上，单条业务流用局部变量传递上游返回值，跨用例公共前置封装成 `fixture` 通过 `return`/`yield` 注入，避免全局变量带来的顺序依赖、数据污染和清理缺失。”

### 2. MySQL 事务 ACID 与 4 种隔离级别（概念）
- **ACID 四大特性（口诀：原一隔持）**：
  1. **原子性（Atomicity）**：事务内 SQL 同生共死，要么全部 `COMMIT`，要么全部 `ROLLBACK`；
  2. **一致性（Consistency）**：事务前后业务总账与约束始终合法（A/I/D 是手段，C 是最终目标）；
  3. **隔离性（Isolation）**：并发事务互不干扰；
  4. **持久性（Durability）**：一旦提交永久落盘，宕机不丢。
- **并发 3 大问题**：
  - **脏读**：读到其他事务未提交的临时数据；
  - **不可重复读**：同事务内两次读**同一行**值变了（被其他事务 `UPDATE` 提交）；
  - **幻读**：同事务内按条件查**同一范围**行数变多或变少（被其他事务 `INSERT`/`DELETE` 提交）。
- **4 种隔离级别（由低到高，越严格越安全但并发性能越低）**：
  - `READ UNCOMMITTED`（读未提交：全不防）→ `READ COMMITTED`（RC 读已提交：防脏读，**Oracle 默认**）→ **`REPEATABLE READ`（RR 可重复读：防脏读 + 不可重复读，MySQL InnoDB 默认）** → `SERIALIZABLE`（串行化：全防，性能最差）。
- **项目联动**：因 InnoDB 默认 `REPEATABLE READ`，`db_util.py` 需开 `autocommit=True` 让每次查库开启最新快照，避免看不到接口刚提交的最新落库数据。
- **稍专业口语表述（面试直接用）**：
  > “事务是把一组关联操作打包成不可分割的逻辑单元，满足原子性、一致性、隔离性、持久性（ACID）。并发事务会引发脏读、不可重复读（同一行被 UPDATE 改值）和幻读（同一范围被 INSERT/DELETE 变行数）；隔离级别从低到高分为读未提交、读已提交、可重复读、串行化，MySQL InnoDB 默认可重复读，Oracle 默认读已提交。所以我写 `pymysql` 查库工具时开了 `autocommit=True`，避免默认可重复读快照导致看不到接口刚提交的数据。”

### 3. 用例设计万能 8 维答题骨架（10 分制模板）
1. **先澄清需求（1 分）**：规则、字段限制、异常阈值与业务约束；
2. **功能测试 + 标方法（3 分）**：正常主流程优先，明确标出等价类、边界值、判定表、场景法、状态转换、错误推测；
3. **非功能 6 维度（3 分，口诀：界易兼性安异）**：界面、易用、兼容、性能、安全（加密/防注入/防爆破/防撞库/越权）、异常（弱网/断网/连点/多端并发）；
4. **优先级意识（1 分）**：明确说出最先测的 3 条 P0 冒烟用例；
5. **深度加分点（2 分）**：抓包/Postman 绕过前端验后端校验、查库核对落库与日志、并发/幂等验防击穿。


---

## Day 13（2026-12-27）：SQL `NOT IN NULL` 陷阱 + `pytest-html` 报告与 4 大 AI 纠偏要点 + Python 保序去重

### 1. SQL 高频面试坑：`NOT IN (子查询)` 遇到 `NULL`
- **现象**：用 `WHERE id NOT IN (SELECT student_id FROM scores ...)` 查“没考某门课的学生”时，只要子查询结果中**出现任意一条 `NULL`**，整条查询就会直接返回 **0 行空结果**（因为 `id != NULL` 的逻辑值是 `UNKNOWN` 而非 `TRUE`）。
- **避坑**：在子查询里显式补 `AND student_id IS NOT NULL`，或者直接改用 `LEFT JOIN ... WHERE 右表.id IS NULL`。
- **跨库小提示**：MySQL 允许 `HAVING` 引用 `SELECT` 别名，但 Oracle/标准 SQL 不允许——写 `HAVING AVG(score) >= 80 AND COUNT(course_id) >= 2` 跨库最稳。

### 2. `pytest-html` 测试报告与 4 大真实 AI 代码纠偏要点
- **独立 HTML 报告**：安装 `pytest-html`，在 `pytest.ini` 的 `addopts` 配置 `--html=reports/report.html --self-contained-html`（并注册 `markers`），运行后自动生成单文件可视化报告，可直接浏览器打开或作为 CI 归档产物。
- **Review AI 接口自动化代码的 4 个高频漏洞（均已落盘 [ai-review-corrections.md](../03-api-and-ai-tests/ai-review-corrections.md)）**：
  1. **只断言 HTTP `200` 假通过**：Snipe-IT 业务拦截也返 `200`，必须联动断言 `status == "error"` + 查库核验落库未篡改；
  2. **未连真系统瞎猜状态码与 JSON 结构**：如把业务拦截乱猜 `422`/`403`、把 `POST` 的 `status/payload` 包装套到 `GET` 上炸 `KeyError`；
  3. **已知未修缺陷漏标 `@pytest.mark.xfail`**：裸跑把构建染红，用 `skip` 又完全不跑；标 `xfail` 未修报 `XFAIL`、修好报 `XPASS` 自动提醒验收；
  4. **查库未判 `None` + 漏开 `autocommit=True`**：防 `TypeError` 与 InnoDB 默认可重复读快照假失败。
- **稍专业口语表述（面试直接用）**：
  > “我把 Snipe-IT 接口自动化扩充到了 19 条，覆盖 CRUD、借还幂等、鉴权越权、参数边界和已知 Bug 回归，通过 `pytest-html` 输出独立 HTML 报告并打通了 `-m smoke` 分组执行。用 AI 辅助写用例时我会重点 Review 四件事：一是防只断言 200 的假通过，补齐业务字段和查库双断言；二是核对抓包真实响应防止 AI 瞎猜状态码和 JSON 层级；三是已知未修缺陷用 `@pytest.mark.xfail` 持续跟踪；四是查库连接开 `autocommit=True` 且取值前判 `None`。”

### 3. Python 笔试高频：列表去重保序（`O(n)` 写法）
- 不能直接 `list(set(nums))`（集合无序会打乱原顺序）；
- 用辅助集合 `seen = set()` 配合结果列表 `res = []`，遍历元素若 `num not in seen` 则同时 `seen.add(num)` 和 `res.append(num)`——因为 `set` 底层是哈希表、查重 `O(1)`，比直接 `if num not in res`（列表查找 `O(n)`）整体快一个量级（`O(n)` vs `O(n²)`）。


---

## Day 14（2026-12-28）：测试基础理论系统化（S 级）+ Snipe-IT 真实测试类型映射 + SQL 窗口函数与 NULL 防坑

### 1. 测试分类全景（6 维度）
- **按阶段**：单元测试（函数/类）→ 集成测试（模块/接口联动）→ 系统测试（完整系统全面验证，测试核心阵地）→ 验收测试（UAT 交付验收）。
- **按看代码**：黑盒（只看输入输出）、白盒（看代码分支与源码排查）、灰盒（接口协议 + 数据库落库 + 日志）。
- **按是否运行**：静态测试（不运行程序：需求评审、用例评审、Code Review）、动态测试（运行程序喂数据执行）。
- **按质量特性**：功能、性能、安全、兼容性、易用性、可靠性（容错/断网恢复）。
- **按执行方式**：手工测试、自动化测试。
- **按特殊目的**：冒烟（提测准入快测主流程）、回归（验修好 + 防改坏旧功能）、α 测试（内部环境内测）、β 测试（外部真实用户公测）、探索性测试。

### 2. 开发模型与测试
- **瀑布模型**：需求→设计→编码→测试→上线，测试介入太晚、返工成本极高。
- **V 模型**：左侧开发与右侧测试一一对应（编码↔单元、详设↔集成、概设↔系统、需求↔验收），仍要编码后才测。
- **W 模型（双 V）**：测试与开发并行，从需求评审阶段即同步介入测文档（静动态结合）。
- **敏捷迭代（Scrum）**：1～2 周短迭代，开发编码期测试同步**编写并评审测试用例、准备测试数据与接口脚本、搭建测试环境**（绝不干等提测）。

### 3. 用例 8 要素与评审
- **8 要素**：编号、所属模块、标题、优先级（P0～P3）、前置条件、操作步骤、**具体测试数据**（禁含糊）、**可客观判定的预期结果**（禁写“正常显示”）。
- **用例评审**：测试主讲（会前预审、会后归档），产品把关业务规则、开发把关技术边界、测试同行把关粒度与设计方法覆盖。

### 4. Bug 生命周期、定级四象限与异常处理
- **生命周期**：主链路 `新建 → 指派 → 已解决 → 回归验证 → 关闭 / 重新打开`；4 分支 `拒绝 / 延期 / 重复 / 无法复现`。
- **严重程度 vs 优先级**：严重程度看对系统的客观破坏多大，优先级看开发修复排期有多急。
  - **低严重 + 高优先级**：首页公司 Logo 错、大促主标题错别字；
  - **高严重 + 低优先级**：极冷门小众入口或旧版浏览器下的崩溃。
- **开发不认可 Bug（4 步）**：① 自查环境/数据/步骤排除误报；② 带 PRD 原文 + 截图/抓包/查库/日志证据对齐开发；③ 需求分歧拉产品经理裁定；④ 高风险推不动拉负责人拍板并在缺陷平台书面留痕。
- **偶现 Bug（4 步）**：① 第一时间保现场（绝不随手刷新），存截图/抓包/精确时间点；② 按时间点捞服务端日志并查库；③ 从并发连点、弱网超时重试、缓存/Token 过期、特定脏数据 4 方向提高复现率；④ 有证据即提单注明复现概率并持续跟踪。

### 5. 测试计划、测试报告、准入准出与停止测试
- **测试计划（测前）**：背景目标、范围（含不测项）、策略方法、环境分工、排期、风险与准入准出。
- **测试报告（上线前）**：明确上线结论（放最前）、执行与通过率、缺陷统计分布、遗留风险评估、环境版本、复盘建议。
- **提测准入**：开发完成自测联调 + 提供变更说明 + **冒烟测试 100% 通过**。
- **上线准出（停止测试）**：P0/P1 核心用例 100% 通过、**致命/严重 Bug 清零**、低优遗留经产品/开发/测试三方评审确认可延期、回归通过并出报告。

### 6. Snipe-IT 真实测试类型映射（仅含截至 Day 14 已实做内容）
- **集成/系统测试**：Postman/Newman + pytest 接口联调查库；52 条核心用例覆盖资产/用户/CSV/权限全链路。
- **黑/灰/白盒**：黑盒（Web 页面边界/状态机/等价类）；灰盒（接口 + F12 抓包 + MariaDB 落库 + `laravel.log`）；轻度白盒（容器查 PHP 源码证伪 `Pending` `By Design`、定位 `BUG-001` 与 `BUG-002` 源码根因）。
- **静态/动态**：静态（测试计划/脑图/4 案例 AI 代码 Code Review）；动态（手工执行/Newman/19 条 pytest 自动化）。
- **质量特性**：功能（CRUD/借还/CSV/API 绕过）、安全（`401`/`403` 水平与垂直越权、20 年 Token 风控、XSS/SQL 注入/CSV 公式注入转义）、可靠性/异常（`Offline` 断网恢复、`Slow 3G` 弱网防连点、双标签页并发与借出幂等——**注：弱网防连点不是性能测试**）、界面/易用（`BUG-004` 报错表溢出 `2758px` 与缺定位列）。
- **回归/冒烟**：`@pytest.mark.smoke`、`BUG-001` 回归、`BUG-002`/`BUG-003` `@pytest.mark.xfail`。

### 7. SQL 窗口函数与 `NULL` 隐蔽防坑补记
- **分组 Top-N**：`ROW_NUMBER() OVER (PARTITION BY 分组列 ORDER BY 排序列 DESC) AS rn`，外层 `WHERE t.rn <= N`（防脏单补 `AND amount IS NOT NULL`；并列保留用 `DENSE_RANK()`）。
- **条件求和防 `NULL`**：`SUM(CASE WHEN cond THEN IFNULL(amount, 0) ELSE 0 END)`，防止满足条件但 `amount` 为 `NULL` 时整列返回 `NULL` 而非 `0`。


---

## Day 15（2026-12-29）：HTTP 系统化 + 接口测试设计 6 维度与四层断言 + Mock + SQL DDL/DML

### 1. URL、HTTP 报文与 5 种方法
- **URL 6 部分**：`协议://主机:端口/路径?查询参数#锚点`（HTTP 默认 `80`，HTTPS 默认 `443`；`#锚点` 不发给服务器）。
- **报文 4 部分**：请求（请求行 / 请求头 / 空行 / 请求体）；响应（状态行 / 响应头 / 空行 / 响应体）。
- **5 种方法**：`GET`（查、幂等）、`POST`（增/写、非幂等）、`PUT`（**全量更新**整条覆盖、幂等）、`PATCH`（**局部更新**只改传入字段）、`DELETE`（删、幂等）。

### 2. GET vs POST（S 级最高频）+ 无状态 & HTTPS
- **GET vs POST**：语义（查幂等 vs 写非幂等）；传参（URL 查询串受长度限仅文本 vs Body 协议不限长支持 JSON/文件）；缓存（可缓存收藏回退无害 vs 默认不缓存）；**安全防坑：HTTP 下两者皆明文，POST 并不比 GET 更安全（仅避免了参数留在 URL 历史和服务器访问日志里），真正防窃听篡改靠 HTTPS**。
- **HTTP 无状态**：服务端不主动记住前后请求关系，靠每次请求携带 Cookie / Session / Token 自报身份。

### 3. 常用请求头 & 状态码全表
- **5 大请求头**：
  - `Content-Type` 必背 3 值：`application/json`（JSON）、`application/x-www-form-urlencoded`（普通表单）、`multipart/form-data`（文件上传）；
  - `Accept`（期望响应格式）、`Authorization`（`Bearer <token>`）、`Cookie`、`User-Agent`。
- **高频状态码**：`301` 永久重定向、`302` 临时重定向、`304` 协商缓存命中、`400` 语法/参数错、`401` 未认证、`403` 无权限越权、`404` 路径/资源不存在、`405` 方法不支持、`415` `Content-Type` 不支持、`422` 业务参数校验失败、`429` 触发限流、`500` 后端代码异常、`502` 网关连不上后端、`503` 服务暂不可用、`504` 后端响应超时。

### 4. 接口测试设计 6 大维度 + 四层断言 + Mock
- **6 维度**：① 正常场景（全必填 / 含选填）；② 参数校验（必填、类型、长度边界、格式、空值、特殊字符、非法枚举/外键）；③ 业务逻辑与接口关联（唯一性、状态流转、增查改删闭环）；④ 鉴权越权（`401`、`403` 垂直/水平）；⑤ 幂等并发（防重放/并发脏数据）；⑥ 协议与安全（`405`/`415`/`400`、SQL 注入/XSS）。
- **四层断言**：HTTP 状态码 → JSON 结构与字段类型 → 业务字段值（防 `200 + error` 假通过）→ 数据库落库核验。
- **Mock**：用工具（Postman Mock / Fiddler AutoResponder / `unittest.mock`）伪造可控假响应，解耦第三方或未就绪下游依赖并稳定测异常分支。

### 5. SQL DDL/DML 造数与 `DELETE` vs `TRUNCATE` vs `DROP`
- 建表末尾建议补 `ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;` 防中文乱码。
- **`DELETE`（DML）**：按 `WHERE` 逐行删，支持事务 `ROLLBACK`，自增 ID 继续递增；
- **`TRUNCATE`（DDL）**：一次性清空整表数据页，不可回滚，速度极快，重置 `AUTO_INCREMENT` 为 1；
- **`DROP`（DDL）**：连数据带表结构一起彻底删除，不可回滚。

---

## Day 16（2026-12-30）｜保底复习：SQL 日期函数防索引失效 + 用例设计「精炼清单体」

### 1. SQL 日期过滤防索引失效（直接关联 `M05`）
- **踩坑写法**：`WHERE DATE_FORMAT(paid_at, '%Y-%m') = '2026-12'` —— 对索引列套函数，MySQL 无法走 `paid_at` B+ 树索引，触发全表扫描。
- **标准写法（半开区间，走范围索引 `range`）**：
  ```sql
  WHERE paid_at >= '2026-12-01' AND paid_at < '2027-01-01'
  ```
- **左连接简洁统计**：当 `ON` 已过滤 `o.status = 'paid'` 时，`SELECT` 不必再套 `CASE WHEN`，直接写 `COUNT(o.id)` 与 `ROUND(IFNULL(SUM(o.amount), 0), 2)`。

### 2. 用例设计「精炼清单体」（10 分钟拿 7.5+ 分不写废话）
- 原则：**宁可用短语列满必考骨架，也绝不跳过自己澄清的边界值与高危安全点**。
- 12～15 行结构：澄清 3 句 → 功能 5 行（所有边界具体值 + 标方法名）→ 非功能 4 行（安全必写 2 条 + 弱网/并发 + 界面/兼容 + 性能）→ P0 3 条 → 深度 2 条（绕过前端直调接口 + 落盘/落库一致性）。
- **文件上传必考安全与深度三板斧**：① `.exe`/`.php` 改后缀 `.jpg` 验 Magic Number 文件头；② 文件名 `../../` 路径穿越与 XSS 转义；③ Postman/Fiddler 绕前端直传超限/非法文件 + 核对实体文件存储与 DB 记录一致性。
