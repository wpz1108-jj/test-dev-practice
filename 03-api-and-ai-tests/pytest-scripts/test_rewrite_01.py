import os
import pytest
import requests
import uuid
import pymysql

@pytest.fixture(scope="session")
def admin_session():
    token = os.getenv("SNIPEIT_TOKEN")
    assert token, "请先在终端设置环境变量 SNIPEIT_TOKEN"

    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {token.strip()}",
        "Accept": "application/json",
    })
    return session


@pytest.fixture
def temp_asset(admin_session):
    unique_tag = f"AUTO-TEST-{uuid.uuid4().hex[:8].upper()}"
    body ={
        "asset_tag": unique_tag,
        "name":  f"Pytest Temp Laptop {unique_tag}",
        "model_id": 2,
        "status_id":2,
    }
    resp = admin_session.post(
        "http://localhost:8000/api/v1/hardware",
        json=body,
    )
    asset_id = resp.json()["payload"]["id"]
    yield asset_id
    admin_session.delete(f"http://localhost:8000/api/v1/hardware/{asset_id}")

@pytest.mark.parametrize("url,expected_status", [
    ("/api/v1/users/2", 403),
    ("/api/v1/models/2", 403),
])
def test_temp_asset_crud_verify(temp_asset, admin_session):
    """
    临时资产 CRUD 闭环验证（仅接口端）
    验证：temp_asset 创建的资产可通过接口查回，字段完整
    """
    # 通过接口查回 temp_asset 创建的资产
    resp = admin_session.get(
        f"http://localhost:8000/api/v1/hardware/{temp_asset}"
    )
    assert resp.status_code == 200, f"GET 资产失败: {resp.status_code} {resp.text}"

    data = resp.json()
    # 业务层断言：不只看 200
    assert data["status"] == "success", f"业务状态异常: {data}"

    payload = data["payload"]
    # 身份断言：查回来的就是我造的那台
    assert payload["asset_tag"].startswith("AUTO-TEST-"), \
        f"资产标签不符合预期: {payload['asset_tag']}"

    # BUG-001 相关：创建时未传 purchase_cost，应为 NULL
    assert payload["purchase_cost"] is None, \
        f"purchase_cost 应为 NULL，实际: {payload['purchase_cost']}"

    # 其他字段抽查（可选）
    assert payload["model_id"] == 2
    assert payload["status_id"] == 2



def reverse_str_slice(s):
    result = ""
    for ch in s:
        result = ch + result
    return result

def reverse_str_loop1(s):
    return s[::-1]

def count_chars(s):
    count = {}
    for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
    return count



