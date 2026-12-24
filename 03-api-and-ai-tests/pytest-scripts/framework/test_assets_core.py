import json
import pytest
from api_client import SnipeClient
from conftest import BASE_URL


def test_asset_checkout_and_checkin_with_db_verify(admin_client, db, temp_asset):
    """
    核心闭环用例：临时造数 -> 借出给 staff01(id=2) -> 查库验 assigned_to=2 -> 归还 -> 查库验归空
    （跑完由 conftest.py 的 yield 自动清理 temp_asset，不污染原有测试数据）
    """
    asset_id = temp_asset["id"]

    # 1. 接口借出给 staff01 (user_id=2)
    resp_out = admin_client.checkout_asset(asset_id, user_id=2)
    assert resp_out.status_code == 200
    assert resp_out.json().get("status") == "success"

    # 2. 查 MariaDB 核对真实落库：assigned_to 必须是 2
    row_after_out = db.get_asset_by_id(asset_id)
    assert row_after_out is not None
    assert row_after_out["assigned_to"] == 2

    # 3. 接口归还资产
    resp_in = admin_client.checkin_asset(asset_id)
    assert resp_in.status_code == 200
    assert resp_in.json().get("status") == "success"

    # 4. 再查 MariaDB 核对真实落库：assigned_to 必须清空为 None
    row_after_in = db.get_asset_by_id(asset_id)
    assert row_after_in["assigned_to"] is None


@pytest.mark.parametrize(
    "case_name, method, path, payload, expected_keyword",
    [
        (
            "靶点1-强删有在借资产员工",
            "DELETE",
            "/api/v1/users/2",
            None,
            "assigned",
        ),
        (
            "靶点2-强借Pending不可部署资产",
            "POST",
            "/api/v1/hardware/8/checkout",
            {"checkout_to_type": "user", "assigned_user": 2, "note": "pytest bypass"},
            "not available for checkout",
        ),
        (
            "靶点4-强删被资产引用的型号",
            "DELETE",
            "/api/v1/models/2",
            None,
            "associated with one or more assets",
        ),
    ],
)
def test_business_rule_intercepts(admin_client, case_name, method, path, payload, expected_keyword):
    """
    参数化数据驱动：1 份代码跑 3 组 Day 6 经典绕过拦截靶点
    重点防 Snipe-IT 的“HTTP 200 OK 假象”——必须同时校验 status=='error' 与业务提示
    """
    resp = admin_client.request(method, path, json=payload)
    assert resp.status_code == 200, f"[{case_name}] 状态码异常: {resp.status_code}"
    body = resp.json()
    assert body.get("status") == "error", f"[{case_name}] 未触发业务拦截: {body}"
    # 兼容 messages 可能是字符串（靶点2/4）或字典（靶点1）的情况
    messages_text = json.dumps(body.get("messages"), ensure_ascii=False).lower()
    assert expected_keyword.lower() in messages_text, f"[{case_name}] 报错文案不符: {messages_text}"


def test_unauthenticated_returns_401():
    """未携带 Token 访问受保护接口，应返回标准 HTTP 401"""
    anon_client = SnipeClient(BASE_URL, token=None)
    resp = anon_client.list_assets(limit=5)
    assert resp.status_code == 401
    body = resp.json()
    assert body.get("error") or body.get("message")


def test_staff_horizontal_privilege_escalation_returns_403(staff_client):
    """Phase 2 留白收口：普通员工 Token 越权查他人资产（id=1），应返回 HTTP 403"""
    resp = staff_client.get_asset(1)
    assert resp.status_code == 403
    assert resp.json().get("message") == "This action is unauthorized."


def test_bug001_csv_text_cost_null_in_db(admin_client, db):
    """BUG-001 回归验证：接口与数据库双端核验 ASSET-CSV-TEXTCOST 采购价为 NULL"""
    resp = admin_client.get_asset(12)
    assert resp.status_code == 200
    assert resp.json()["asset_tag"] == "ASSET-CSV-TEXTCOST"
    row = db.get_asset_by_id(12)
    assert row is not None
    assert row["purchase_cost"] is None

def test_bug001_csv_text_cost_null_in_db(admin_client, db):
    resp = admin_client.get_asset(12)
    resp.status_code ==200
    assert resp.json().get["asset_tag"] == "ASSET-CSV-TEXTCOST"
    r0w = db.get_asset_by_id(12)
    assert resp.row["purchase_cost"] is None