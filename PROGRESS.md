# 25 天 QA 实战进度追踪（最新：Day 7，Phase 2 接口攻防通关）

- **近期完成（Day 6～Day 7，12/20 ～ 12/21）**：
  - **SQL 脱稿盲写（连续 2 天打卡）**：
    - Day 6（0/3）：`K8`（单层 `WHERE`）、`C1`（末尾零多逗号）**连续 3 天零失误正式升级 `🟢 已通关`**；
    - Day 7（**1/3 首次一次全对**）：题 2 `INNER JOIN + GROUP BY 主键 + HAVING` 一次全对，题 1 仅错 `COUNT(*)`；`K2`/`S3`/`C5` 推进至连续 2 天零失误，`K1`/`S4`/`C2`/`C4` 升为 `🟡 观察中`。
  - **API 鉴权与 5 大绕过前端靶点实测（落盘至 `02-test-cases/boundary-and-auth-checklist.md`）**：
    - 跑通 `GET /api/v1/hardware`（`200`）、`No Auth`/篡改 Token（`401`，实测本地化字段为 `error` 而非 `message`）与普通员工 `staff01` 垂直越权（`403`，字段为 `message`）；
    - 实测 5 靶点：靶点 1（强删在借员工）、靶点 2（强借 `Pending` 资产 `id=8`）、靶点 4（无物理外键强删已引用型号）均被后端业务层拦截（**HTTP `200 OK` 假象 + `status: "error"`**）；**靶点 3（强删在借资产 `id=3`）放行软删除**（自动清空 `assigned_to` 并记 `checkin from` + `delete` 双日志，但与靶点 1 正反向校验不对称且 `status_id` 仍停在 `2`）；靶点 5 顺带发现普通员工默认可在 `/account/api` 自签 **20 年有效期** Token 的安全风控观察项。
  - **Postman / Newman 工程化与 Python `requests` 实敲**：
    - 完成 `Snipe-IT-QA` 集合环境变量化与脱敏导出（[snipeit-qa-collection.json](03-api-and-ai-tests/postman/snipeit-qa-collection.json)、[snipeit-local.env.template.json](03-api-and-ai-tests/postman/snipeit-local.env.template.json) 与 [README.md](03-api-and-ai-tests/postman/README.md)），**Newman CLI 跑通 5 请求 / 10 断言 / 0 失败（`670ms`，`EXIT_CODE=0`）**；
    - 用 Python `requests` 跑通 3 个核心接口断言场景（`200` / `401` / `200` 业务拦截假象）；沉淀 Cookie/Session/Token/JWT 随堂八股至 `daily-study-notes.md`。
- **暴露薄弱点 & 体感检查点校准（Day 6/7 主动复盘）**：
  - **SQL 残余 4 个红灯**：`K7`（`LEFT JOIN` 计数回潮用 `COUNT(*)`，应为 `COUNT(右表.id)`）、`K10/S1`（列表子查询骨架 `WHERE 子表.外键 IN (SELECT id ...)` + 单列约束 + `IN ('A', 'B')`）、`K6`（无分组误写 `HAVING`）、`S5`（判空误写 `> 0` 应为 `IS NOT NULL`）。
  - **Python 数据结构与接口代码消化度偏低（重要风险提前暴露）**：Day 7 耗时约 4 小时负荷偏重，因对 Python `dict`/`list` 与 `requests` 对象尚不熟，白纸盲写跨度过大导致仅看懂 60%～70%（场景 2/3 由 AI 一键生成）。**校准策略**：从 Day 8 起 Python 日练改用**“三步爬坡法”（带注释骨架 → 人工填空/照样改写，禁用一键生成 → 2 句口述复盘）**，把消化度拉到 90%+ 再进 Day 11 `pytest`；同日不再叠加 2 个以上重脑力新工具/新代码模块。
- **被测系统状态**：Snipe-IT v8.8.6（`localhost:8000`）+ MariaDB 11.8.10（`localhost:3307`）运行稳定；靶点 3 软删 `id=3` 后活跃资产总数 `total=5`；待查重/白盒种子保持 `CANDIDATE-01`（`TC-029` 在借改 `Pending`）、`CANDIDATE-02`（`TC-034` 搜索 `%`/`_` 通配符未转义）及靶点 3 正反向校验不对称。
- **Day 8 第一步任务（12/22，总控 3～3.5 小时减负版）**：① **P0（30 min）**：SQL 脱稿 3 题（攻最后 4 个红灯 `K7/K10/K6/S5` + 验 `K2/S3/C5` 转 `🟢`）；② **P1（35 min）**：Python 补洞（补透昨日 `requests`/`dict` 剩余 30% + 骨架填空法写 15 行极简 `laravel.log` 报错计数）；③ **P2（60 min）**：3 项异常专项（弱网/断网、连点防重放）+ 畸形 CSV 导入攻防；④ **P3（弹性 25 min）**：限时 Laravel 源码白盒定界（AI 指路具体文件与行号）。
