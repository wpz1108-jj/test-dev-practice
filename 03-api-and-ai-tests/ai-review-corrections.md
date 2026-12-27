# AI 辅助测试脚本人工审查与纠偏记录

> **核心价值**：展示在 AI 辅助编写接口自动化脚本时，测试工程师不盲信生成代码，而是通过真实系统协议核对、数据库落库校验与工程规范审查，主动揪出**假通过（False Positive）**、**瞎猜协议/状态码**、**缺陷跟踪标记缺失**与**数据库快照/空值陷阱**。  
> **实际沉淀**：4 个来自 Snipe-IT 自动化实战的真实纠偏案例（Day 10 ～ Day 13）。

---

## 案例 1：仅断言 HTTP `200` 导致重复借出幂等用例“假通过（False Positive）”
- **对应脚本文件**：`03-api-and-ai-tests/pytest-scripts/framework/test_assets_extended.py`（`test_double_checkout_idempotency_intercepted`）
- **测试场景**：对同一台临时资产连续调用 2 次借出接口（第 1 次借给 `user_id=2`，第 2 次改借给 `user_id=1`），验证后端幂等与状态机拦截。
- **AI 原始实现（问题点）**：
  - 第 2 次借出后仅写了 `assert resp2.status_code == 200`，未校验响应体业务状态，也未核对数据库记录。
- **人工核查发现的漏洞**：
  - Snipe-IT 业务拦截和业务成功都返回 HTTP `200 OK`；仅断言 `200` 时，即使后端幂等失效、把资产违规二次改借给 `user_id=1`，用例依然会亮绿灯（典型假通过），完全丧失测试兜底价值。
- **纠偏方案（修改后的断言与查库验证）**：
  - 补充业务字段断言：`body2 = resp2.json()` 且 `assert body2.get("status") == "error"`；
  - 补充 MariaDB 落库双端核验：`row = db.get_asset_by_id(asset_id)`，`assert row is not None` 且 `assert row["assigned_to"] == 2`，确认数据库归属未被第 2 次请求篡改。
- **复盘收获（可用于面试表达）**：
  - “Review AI 写的接口用例，我第一眼就查弱断言——绝不能只判 HTTP 200，必须把断言落到业务状态字段和数据库真实落库上，防止假通过。”

---

## 案例 2：AI 未连真系统瞎猜状态码（`422`/`403`）与 `GET` 接口 JSON 结构
- **对应脚本文件**：`03-api-and-ai-tests/pytest-scripts/test_rewrite_01.py`（Day 12 外部 AI 真实翻车）& `framework/test_assets_extended.py`（`test_create_asset_invalid_params_intercepted`）
- **测试场景**：
  1. 使用管理员 Token 创建重复 `asset_tag`（`ASSET-001`）或负数采购价（`-100`）资产，验证后端参数边界拦截；
  2. 使用管理员 Token 调 `GET /api/v1/hardware/{id}` 核对新建资产字段。
- **AI 原始实现（问题点）**：
  - 凭 REST 惯例把 Snipe-IT 参数拦截乱猜为 `assert resp.status_code == 422`（Day 12 外部 AI 甚至把管理员删 `/users/2`、`/models/2` 业务拦截乱猜成 `403`）；
  - 把 `POST /api/v1/hardware` 的 `{"status": "success", "payload": {...}}` 外层包装错误套用到 `GET /api/v1/hardware/{id}` 上，写出了 `data["status"]`、`data["payload"]["model_id"]`。
- **人工核查发现的漏洞**：
  - 对照前期 Postman / F12 实测基准：Snipe-IT 业务校验与参数拦截实际返回 **HTTP `200` + `{"status": "error", "messages": ...}`**（只有普通员工越权才返 `403`）；
  - `GET /api/v1/hardware/{id}` 顶层直接返回资产字段（无 `status`/`payload` 包装，且型号嵌套在 `model.id`），原代码在真系统一跑即炸 `KeyError: 'status'`。
- **纠偏方案**：
  - 将参数边界用例断言修正为 `assert resp.status_code == 200` + `assert body.get("status") == "error"` + `assert body.get("messages")`；
  - 所有接口断言均以 Postman 实抓真实响应为准，不凭 AI 经验盲猜。
- **复盘收获（可用于面试表达）**：
  - “AI 没连过我的被测系统，经常按通用 REST 习惯乱猜状态码和 JSON 嵌套层级；测试人员必须结合抓包/接口文档把真实协议喂给 AI，并在真环境跑通核验。”

---

## 案例 3：已知未修复缺陷未标 `@pytest.mark.xfail`，导致回归构建持续染红
- **对应脚本文件**：`03-api-and-ai-tests/pytest-scripts/framework/test_assets_extended.py`（`test_bug003_search_wildcard_percent_not_leaking_all` & `test_bug002_import_nonexistent_id_should_not_return_500`）
- **测试场景**：对项目中已提单但开源版本尚未修复的真缺陷（`BUG-003` 搜索 `%` 未转义 LIKE 通配符漏出全表、`BUG-002` 不存在导入 ID 返回 `500`）编写自动化回归用例。
- **AI 原始实现（问题点）**：
  - 直接按理想预期写 `assert total_pct < total_all`，未加任何缺陷状态标记。
- **人工核查发现的漏洞**：
  - 裸跑必挂，导致每次全量回归或 CI 构建都被已知旧 Bug 染红，掩盖新引入的回归故障；如果图省事改成 `pytest.skip`，又会完全不执行、无法在开发修复后自动感知。
- **纠偏方案**：
  - 为已知未修 Bug 统一加上 `@pytest.mark.xfail(reason="BUG-003: ...")`：用例依然每次执行，未修时报告标记 `XFAIL`（不染红构建），开发一旦修复则自动变为 `XPASS` 提醒 QA 验收并摘除标记。
- **复盘收获（可用于面试表达）**：
  - “对已知未修缺陷不能删用例也不能只用 skip，用 `@pytest.mark.xfail` 既能保构建绿色，又能持续追踪修复状态。”

---

## 案例 4：数据库查库未判 `None` 及 InnoDB 默认快照隔离引发假失败
- **对应脚本文件**：`03-api-and-ai-tests/pytest-scripts/framework/db_util.py` & `test_assets_core.py`
- **测试场景**：接口写入/修改资产后，通过长驻的 `session` 级 `pymysql` 连接立即查 MariaDB 核对落库结果。
- **AI 原始实现（问题点）**：
  - 建立 `pymysql.connect(...)` 时未配置 `autocommit=True`；查库后直接 `row["purchase_cost"]` 取值而未先判断 `row is not None`。
- **人工核查发现的漏洞**：
  - MySQL InnoDB 默认隔离级别为可重复读（`REPEATABLE READ`），同一连接在未提交事务内多次查询会一直读到旧快照，导致接口已成功修改数据、查库却读到旧值触发假失败；
  - 若查不到记录 `fetchone()` 返回 `None`，直接下标取值会报 `TypeError` 而非清晰的断言失败信息。
- **纠偏方案**：
  - `SnipeDB` 初始化显式开启 `autocommit=True` 与 `DictCursor`；所有查库断言统一先写 `assert row is not None`，再断言具体字段值。
- **复盘收获（可用于面试表达）**：
  - “自动化查库踩过 InnoDB 默认可重复读快照的坑，开启 `autocommit=True` 并在取字段前强制判 `None`，才彻底消除了快照假失败和空指针异常。”
