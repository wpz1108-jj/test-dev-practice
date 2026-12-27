import os
import uuid
import pytest
from api_client import SnipeClient
from conftest import BASE_URL


# ==================== 1. CRUD 完整闭环（+3 条） ====================

@pytest.mark.smoke
@pytest.mark.crud
def test_list_assets_pagination_and_structure(admin_client):
    """查询资产列表分页结构：验证 total、rows 类型及 limit 条数约束"""
    resp = admin_client.list_assets(limit=3)
    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body.get("total"), int)
    assert isinstance(body.get("rows"), list)
    assert len(body["rows"]) <= 3
    assert body["total"] >= len(body["rows"])


@pytest.mark.crud
def test_update_asset_name_and_cost_with_db_verify(admin_client, db, temp_asset):
    """修改资产名称与采购价 + 查库双端核验（跑完由 temp_asset 自动清理）"""
    asset_id = temp_asset["id"]
    new_name = f"Updated-{temp_asset['asset_tag']}"

    resp = admin_client.update_asset(asset_id, name=new_name, purchase_cost=4999.99)
    assert resp.status_code == 200
    body = resp.json()
    assert body.get("status") == "success", f"更新失败: {body}"

    row = db.get_asset_by_id(asset_id)
    assert row is not None
    assert row["name"] == new_name
    assert float(row["purchase_cost"]) == 4999.99


@pytest.mark.crud
def test_delete_asset_sets_deleted_at_in_db(admin_client, db):
    """删除资产落库校验：确认 Snipe-IT 采用软删除（写入 deleted_at）而非物理删行"""
    unique_tag = f"AUTO-DEL-{uuid.uuid4().hex[:8].upper()}"
    resp_create = admin_client.create_asset(asset_tag=unique_tag, name=f"Del Test {unique_tag}")
    assert resp_create.status_code == 200
    assert resp_create.json().get("status") == "success"
    asset_id = resp_create.json()["payload"]["id"]

    resp_del = admin_client.delete_asset(asset_id)
    assert resp_del.status_code == 200
    assert resp_del.json().get("status") == "success"

    row = db.get_asset_by_id(asset_id)
    assert row is not None, "软删除后数据库行不应消失"
    assert row["deleted_at"] is not None, "软删除后 deleted_at 必须有时间戳"


# ==================== 2. 借还状态流转与幂等（+2 条） ====================

@pytest.mark.boundary
def test_double_checkout_idempotency_intercepted(admin_client, db, temp_asset):
    """重复借出幂等拦截：同一资产连续借出 2 次，第 2 次必须被后端拦截且库内归属不变"""
    asset_id = temp_asset["id"]

    # 第 1 次借出给 staff01(id=2) -> 应成功
    resp1 = admin_client.checkout_asset(asset_id, user_id=2)
    assert resp1.status_code == 200
    assert resp1.json().get("status") == "success"

    # 第 2 次重放借出（改借给 id=1）-> 业务拦截 + 查库双端核验
    resp2 = admin_client.checkout_asset(asset_id, user_id=1)
    assert resp2.status_code == 200
    body2 = resp2.json()
    assert body2.get("status") == "error", f"重复借出未被拦截，实际返回: {body2}"

    row = db.get_asset_by_id(asset_id)
    assert row is not None
    assert row["assigned_to"] == 2, f"第 2 次非法借出竟篡改了数据库归属: {row['assigned_to']}"




@pytest.mark.boundary
def test_checkin_idle_asset_intercepted(admin_client, temp_asset):
    """非法状态流转：对未借出的空闲资产强行归还，后端必须返回业务 error"""
    resp = admin_client.checkin_asset(temp_asset["id"])
    assert resp.status_code == 200
    body = resp.json()
    assert body.get("status") == "error", f"空闲资产归还竟未被拦截: {body}"


# ==================== 3. 鉴权与垂直越权补全（+3 条） ====================

@pytest.mark.auth
def test_tampered_token_returns_401():
    """篡改合法 Token 末位字符调受保护接口，必须返回 HTTP 401"""
    raw_token = os.getenv("SNIPEIT_TOKEN", "")
    assert raw_token, "请先配置 SNIPEIT_TOKEN"
    bad_token = raw_token[:-1] + ("A" if raw_token[-1] != "A" else "B")
    bad_client = SnipeClient(BASE_URL, token=bad_token)

    resp = bad_client.list_assets(limit=5)
    assert resp.status_code == 401
    body = resp.json()
    assert body.get("error") or body.get("message")


@pytest.mark.auth
def test_staff_vertical_privilege_delete_asset_returns_403(staff_client, db):
    """垂直越权：普通员工 Token 强删资产 id=8，必须返回 403 且查库确认未被删除"""
    resp = staff_client.delete_asset(8)
    assert resp.status_code == 403
    assert resp.json().get("message") == "This action is unauthorized."

    row = db.get_asset_by_id(8)
    assert row is not None
    assert row["deleted_at"] is None


@pytest.mark.auth
def test_staff_vertical_privilege_create_asset_returns_403(staff_client):
    """垂直越权：普通员工 Token 尝试创建资产，必须返回 403"""
    unique_tag = f"STAFF-FORBID-{uuid.uuid4().hex[:6].upper()}"
    resp = staff_client.create_asset(asset_tag=unique_tag, name="Forbidden Asset")
    assert resp.status_code == 403
    assert resp.json().get("message") == "This action is unauthorized."


# ==================== 4. 参数边界数据驱动（+2 条） ====================

@pytest.mark.boundary
@pytest.mark.parametrize(
    "case_name, asset_tag, extra_fields",
    [
        ("边界1-重复资产编号拦截", "ASSET-001", {}),
        ("边界2-负数采购金额拦截", f"AUTO-NEG-{uuid.uuid4().hex[:6].upper()}", {"purchase_cost": -100}),
    ],
)
def test_create_asset_invalid_params_intercepted(admin_client, case_name, asset_tag, extra_fields):
    """参数边界拦截：重复编号、负数金额创建资产，Snipe-IT 返回 HTTP 200 + status=='error' + 错误明细"""
    resp = admin_client.create_asset(
        asset_tag=asset_tag,
        name=f"Invalid Param {case_name}",
        **extra_fields,
    )
    assert resp.status_code == 200, f"[{case_name}] HTTP 状态码异常: {resp.status_code}"
    body = resp.json()
    assert body.get("status") == "error", f"[{case_name}] 非法参数未被拦截，实际返回: {body}"
    assert body.get("messages"), f"[{case_name}] 缺少具体错误提示信息: {body}"


# ==================== 5. 已知缺陷回归（+2 条） ====================

@pytest.mark.regression
@pytest.mark.xfail(reason="BUG-003: 搜索框输入 % 未转义 SQL LIKE 通配符，返回全表资产（已知待修复）")
def test_bug003_search_wildcard_percent_not_leaking_all(admin_client):
    """BUG-003 回归：搜索框输入 % 不应因未转义 LIKE 通配符而漏出全表资产"""
    resp_all = admin_client.list_assets(limit=50)
    assert resp_all.status_code == 200
    total_all = resp_all.json()["total"]

    resp_pct = admin_client.list_assets(limit=50, search="%")
    assert resp_pct.status_code == 200
    total_pct = resp_pct.json()["total"]

    assert total_all > 0
    assert total_pct < total_all, f"BUG-003 复现: search=% 返回 {total_pct} 条，与全表 {total_all} 条一致"


@pytest.mark.regression
@pytest.mark.xfail(reason="BUG-002(L307): 不存在的导入 ID 硬编码返回 500 而非 404")
def test_bug002_import_nonexistent_id_should_not_return_500(admin_client):
    """BUG-002 回归（只读无副作用分支）：不存在的导入 ID 应返回 404，不应返回 500"""
    resp = admin_client.request("POST", "/api/v1/imports/process/999999")
    assert resp.status_code == 404, f"BUG-002 复现: 实际返回 HTTP {resp.status_code}"
