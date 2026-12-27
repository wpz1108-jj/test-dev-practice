import requests


class SnipeClient:
    """代码版 Postman：只负责发 HTTP 请求，不写任何 assert 断言"""

    def __init__(self, base_url, token=None, timeout=5):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        headers = {"Accept": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        self.session.headers.update(headers)

    def request(self, method, path, params=None, json=None):
        """通用请求入口，方便 @pytest.mark.parametrize 数据驱动复用"""
        url = f"{self.base_url}{path}"
        return self.session.request(
            method=method,
            url=url,
            params=params,
            json=json,
            timeout=self.timeout,
        )

    def list_assets(self, limit=5, search=None):
        params = {"limit": limit}
        if search is not None:
            params["search"] = search
        return self.request("GET", "/api/v1/hardware", params=params)

    def get_asset(self, asset_id):
        return self.request("GET", f"/api/v1/hardware/{asset_id}")

    def create_asset(self, asset_tag, name, model_id=2, status_id=2, **extra):
        payload = {
            "asset_tag": asset_tag,
            "name": name,
            "model_id": model_id,
            "status_id": status_id,
        }
        payload.update(extra)
        return self.request("POST", "/api/v1/hardware", json=payload)

    def update_asset(self, asset_id, **fields):
        return self.request("PATCH", f"/api/v1/hardware/{asset_id}", json=fields)

    def checkout_asset(self, asset_id, user_id, note="pytest auto checkout"):
        payload = {
            "checkout_to_type": "user",
            "assigned_user": user_id,
            "note": note,
        }
        return self.request("POST", f"/api/v1/hardware/{asset_id}/checkout", json=payload)

    def checkin_asset(self, asset_id, note="pytest auto checkin"):
        return self.request("POST", f"/api/v1/hardware/{asset_id}/checkin", json={"note": note})

    def delete_asset(self, asset_id):
        return self.request("DELETE", f"/api/v1/hardware/{asset_id}")
