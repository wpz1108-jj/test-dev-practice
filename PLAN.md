# 个人 4 周软件测试速成 & Snipe-IT 真实作品集总控计划（校准版）

> **被测系统（SUT）**：Snipe-IT `v8.8.6`（`grokability/snipe-it`）+ MariaDB `11.8.10`（Docker Compose 部署）  
> **最新校准日期**：2026-12-16（Day 2 结束，已完成前两周强化校准）

---

## 一、核心定位与硬性执行规则

1. **目标定位**：瞄准南京正规自研科技公司及国企子公司的 **“软件测试 / AI 辅助测试”日常实习**（同时补齐初级应用运维与常规技术岗必考的工程基础），不盲目对标纯后端开发。
2. **强约束“先教后考 + 终端/真库实敲验收”**：
   - 所有新知识点一律**先用大白话讲透，再出场景实战题**；
   - 所有 **Linux 命令** 和 **SQL 语句** 必须出真实场景题，在 **Docker 容器终端** 或 **Navicat（Snipe-IT 真库）** 中亲手敲出并贴运行结果验收，**严禁只看不练**。
3. **严禁大包大揽**：SQL、Linux 命令、用例设计、Bug 定界由本人先动手产出，AI 逐条批改挑漏。
4. **AI 辅助 + 人工核验工作流**：第 3 周自动化必须“先审测试计划（Plan）→ 再生成脚本 → 人工核查断言、边界与真实数据库落库”，主动揪出 AI 假通过/漏测。
5. **每日双轨 + 复盘 + 自然提交**：每日推进【前半段基础 + 后半段项目】，收尾 15 分钟更新 `PROGRESS.md` 与 `troubleshooting-log.md`，按周分批 Git Commit 推送至 GitHub。

---

## 二、4 周分阶段实战路线图

### 第 1 周：测试底座 + 真库 SQL + Linux 高频实操 + 深度探索（Day 1～6）

#### ✅ Day 1～2（已完成）
- **基础**：软件测试 7 步标准流程、4 大用例设计方法（等价类、边界值、判定表、场景法）、MySQL 单表与多表联查语法。
- **项目**：Windows 11 + Docker Desktop (WSL2) 一键部署 Snipe-IT `v8.8.6` + MariaDB `11.8.10`（解决 WSL2 兼容与 Windows 挂载大小写报 500 问题）；完成状态拦截（`deployable=1`）、禁用/删除有未归还资产员工差异核验、Chrome 无痕窗口隔离 Cookie 实测 URL 垂直越权；输出 `test-plan.md` 与 `business-mindmap.md` 初版。

#### 🔥 Day 3～6（校准强化版）
1. **Linux 实战（直接在 Docker 容器终端里敲，共 20 个核心高频命令，分四组练熟）**
   - **进程管理（2 个）**：`ps`、`kill`
   - **文件与统计（9 个）**：`cd`、`ls`、`cat`、`tail`、`grep`、`wc`、`du`、`echo`、`find`
   - **网络排查（4 个）**：`ping`、`curl`、`telnet`、`netstat`
   - **资源与基础操作（5 个）**：`df`、`free`、`chmod`、`tar`、`vim`（基础编辑与保存退出）
   - *边界剔除*：不碰 K8s、防火墙（iptables/firewalld）、复杂 Shell 编程等深层运维内容。
   - *验收标准*：每组学完立刻在 `snipeit_app` / `snipeit_db` 容器终端（或 WSL）完成场景题并贴输出验收（如用 `tail -f` / `grep` 查 Laravel 日志、用 `find`/`wc` 统计日志文件、用 `curl` 探活本地服务）。
2. **协议与数据库概念补盲**
   - **HTTP 协议核心**：请求方法、Header、Cookie / Session / Token 机制；重点辨析状态码 **`401` vs `403`**、**`500` vs `502` vs `504`**（及 `200`/`302`/`400`/`404`/`422`）。
   - **数据库核心概念补盲**：吃透 **主键（PK）、外键（FK）、唯一键（UK）** 的概念、约束作用与真实表关联逻辑（结合 Snipe-IT 的 `assets`、`users`、`status_labels`、`action_logs` 现场印证）。
3. **Snipe-IT 实战提深与高密度用例沉淀**
   - **跳过浅层单表填表操作**，直接结合**状态转换法 + 错误推测法**，设计 **“跨模块异常场景 + 多表联查 SQL 核对一致性”**（例如：禁用名下仍有在借资产的员工后，联查 `assets`、`users`、`action_logs` 核对数据是否矛盾）；
   - 实测 **双标签页并发抢占借出、唯一键/金额极端边界、基础 XSS 转义**；
   - 沉淀 **60～80 条高密度核心测试用例** 至 `02-test-cases/core-test-cases.csv` 与 `boundary-and-auth-checklist.md`。

---

### 第 2 周：接口攻防 + 异常专项 + 三证合一缺陷定界（Day 7～13，保持高强度）

1. **接口攻防（Postman + Newman）**
   - 调通 Snipe-IT REST API（Personal Access Token / **Bearer Token** 鉴权）；
   - **核心攻防测试**：重点验证 **绕过前端置灰按钮直调后端 API**（强删名下有未归还资产的员工、强借 `Pending` 资产、水平/垂直越权读写他人数据）；
   - 工程化进阶：配置 Postman 环境变量参数化、编写 JS `Tests` 断言脚本、使用 **Newman** 命令行批量执行并导出集合至 `03-api-and-ai-tests/postman/`。
2. **异常专项实测**
   - **弱网 / 断网**：Chrome F12 Network 模拟 `Slow 3G` / `Offline` 提交资产创建与借还表单，验证前端超时提示与后端落库是否产生半截脏数据；
   - **幂等性 / 重复提交**：连续快速点击或重放接口请求，验证是否产生重复资产或冲突日志；
   - **CSV 批量导入边界**：构造超长字段、缺失必填项、重复 `asset_tag`、编码/特殊字符畸形 CSV 文件，测试导入容错与错误提示。
3. **缺陷定界证据链（三证合一）**
   - 严格执行 **“浏览器 F12 Network 抓包 + Docker 容器 `laravel.log` 日志 + MariaDB 真库查表”** 三证合一，精准区分前端 Bug、后端逻辑 Bug 与数据库约束问题；
   - 沉淀 **5～8 份规范缺陷单**（含截图与日志证据）至 `04-bug-reports/`。

---

### 第 3 周：AI 辅助自动化 + 研二差异化加餐 + 真实开源 Issue（Day 14～20，保持原计划不变）

1. **AI 辅助自动化（工程规范 + 人工纠偏）**
   - 理解并实战 `pytest` + `requests` 分层脚本（含 **Fixture 数据初始化与清理、`@pytest.mark.parametrize` 参数化、`pymysql` 直连校验真实落库、HTML / Allure 测试报告**）+ 浏览器端到端（E2E）核心链路脚本；
   - 严格执行“先评审 Plan → 再生成代码 → 人工核验”，在 `03-api-and-ai-tests/ai-review-corrections.md` 中沉淀 **≥ 3 个“AI 假通过 / 弱断言 / 漏边界 / 未核落库 → 人工纠偏”** 真实案例。
2. **研二差异化加餐（拉开实习生差距）**
   - **轻量级并发压测（Locust）**：对 Snipe-IT 资产列表查询及并发借出接口执行轻量性能与并发防超发压测，记录 QPS、P95 响应时间、容器 `docker stats` CPU/内存表现；
   - **持续测试（CI）演示**：编写轻量 **GitHub Actions** 工作流配置，展示自动化回归持续集成思维。
3. **开源社区真实贡献**
   - 筛选 1～2 个确认存在、可稳定复现且未重复的真实缺陷，整理英文复现步骤、环境版本、日志与查库证据，向 `grokability/snipe-it` 提交真实 **GitHub Issue**，并记录在 `04-bug-reports/github-issues-log.md`。

---

### 第 4 周：作品集封箱 + 简历重构 + 面试通关（Day 21～28，保持原计划不变）

1. **手写 SQL 与高频面试八股冲刺**
   - 面试高频手写 SQL 冲刺：窗口函数（`ROW_NUMBER()` / `RANK()`）、分组 Top-N、自连接与多表聚合；
   - 测试与基础技术八股扫盲：登录/支付/抢购/高并发场景用例设计、如何定位前后端 Bug、TCP 三次握手/HTTPS、Cookie vs Session vs JWT、MySQL 索引与事务隔离级别、Docker / Redis / Kafka / ES 核心概念。
2. **作品集封箱交付**
   - 输出完整的 [test-summary-report.md](05-summary-and-interview/test-summary-report.md)（《项目测试总结报告》）与高质量门面 [README.md](README.md)（架构、测试策略、量化数据、GitHub Issue 链接），整理完善整个仓库提交记录。
3. **简历落地与面试实战**
   - 将 **“Snipe-IT 全链路测试（含安全越权、三证合一排错、AI 自动化纠偏、Locust 轻压测）+ 研二科研模型评测经历”** 改写为高含金量软件测试实习简历描述；
   - 打磨 3 分钟项目自述逐字稿、完成 **2 轮高仿真技术面试深挖模拟**；
   - 提炼 **3 个可直接复用于国企与考公/考编面试**的“风险防控、复杂问题排查、跨角色沟通”实务案例，存入 [interview-prep.md](05-summary-and-interview/interview-prep.md)。
