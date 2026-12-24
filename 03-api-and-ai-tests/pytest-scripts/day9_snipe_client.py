import os
import requests


class SnipeClient:
    def __init__(self, base_url, token, timeout=5):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "Authorization": f"Bearer {token}",
        })

    def list_assets(self, limit=5):
        resp = self.session.get(
            f"{self.base_url}/api/v1/hardware",
            params={"limit": limit},
            timeout=self.timeout,
        )
        return resp

    def get_asset(self, asset_id):
        resp = self.session.get(
            f"{self.base_url}/api/v1/hardware/{asset_id}",
            timeout=self.timeout,
        )
        return resp


if __name__ == "__main__":
    token = os.getenv("SNIPEIT_TOKEN")
    assert token, "请先设置环境变量 SNIPEIT_TOKEN"
    client = SnipeClient("http://localhost:8000", token)

    r_list = client.list_assets(limit=5)
    assert r_list.status_code == 200
    list_data = r_list.json()
    assert "total" in list_data
    assert isinstance(list_data.get("rows"), list)

    r_detail = client.get_asset(12)
    assert r_detail.status_code == 200
    data = r_detail.json()
    assert data["id"] == 12
    assert data["asset_tag"] == "ASSET-CSV-TEXTCOST"

    print("[PASS] SnipeClient 最小封装验收通过！")
