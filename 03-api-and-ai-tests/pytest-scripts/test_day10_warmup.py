import os
import pytest
from day9_snipe_client import SnipeClient


@pytest.fixture
def client():
    """前置准备：统一造好带 Token 的代码版 Postman，发给每条用例直接用"""
    token = os.getenv("SNIPEIT_TOKEN")
    assert token, "请先在终端设置环境变量 SNIPEIT_TOKEN"
    return SnipeClient("http://localhost:8000", token)


# 【示范用例 1】照着它看结构：函数名以 test_ 开头，括号里写 client 自动领工具
def test_list_assets(client):
    resp = client.list_assets(limit=5)
    assert resp.status_code == 200
    data = resp.json()
    assert "total" in data
    assert isinstance(data.get("rows"), list)


# 【照改练习：已验收代码逻辑】
def test_get_csv_asset(client):
    resp = client.get_asset(12)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 12
    assert data["asset_tag"] == "ASSET-CSV-TEXTCOST"
