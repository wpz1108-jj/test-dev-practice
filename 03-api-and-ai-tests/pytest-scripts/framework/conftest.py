import os
import uuid
from pathlib import Path
import pytest
from api_client import SnipeClient
from db_util import SnipeDB


def _load_local_env():
    """自动加载同目录 .env 文件（不覆盖已显式设置的外部环境变量，方便 PyCharm 单条/全量直接点运行）"""
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


_load_local_env()

BASE_URL = os.getenv("SNIPEIT_BASE_URL", "http://localhost:8000")


@pytest.fixture(scope="session")
def admin_client():
    """全场共用 1 个管理员客户端（scope=session，省去反复建 Session）"""
    token = os.getenv("SNIPEIT_TOKEN")
    assert token, "请先设置环境变量 SNIPEIT_TOKEN（Snipe-IT 管理员 Token）"
    return SnipeClient(BASE_URL, token=token)


@pytest.fixture(scope="session")
def staff_client():
    """普通员工客户端（用于测 API 垂直/水平越权；未配置 Token 时优雅跳过）"""
    token = os.getenv("SNIPEIT_STAFF_TOKEN")
    if not token:
        pytest.skip("未设置 SNIPEIT_STAFF_TOKEN，跳过低权限越权用例")
    return SnipeClient(BASE_URL, token=token)


@pytest.fixture(scope="session")
def db():
    """全场共用 1 个数据库连接，所有测试结束后由 yield 后半段自动关闭"""
    password = os.getenv("SNIPEIT_DB_PASS")
    assert password is not None, "请先设置环境变量 SNIPEIT_DB_PASS（数据库密码）"
    snipe_db = SnipeDB(
        host=os.getenv("SNIPEIT_DB_HOST", "127.0.0.1"),
        port=os.getenv("SNIPEIT_DB_PORT", "13306"),
        user=os.getenv("SNIPEIT_DB_USER", "snipeit"),
        password=password,
        database=os.getenv("SNIPEIT_DB_NAME", "snipeit"),
    )
    try:
        yield snipe_db
    finally:
        snipe_db.close()


@pytest.fixture(scope="function")
def temp_asset(admin_client):
    """
    核心亮点：前置造专属临时资产 + yield 移交给用例 + 后置异常安全清理脏数据
    每条用例独享 1 台新资产（scope=function），跑完无论成功还是报错都自动删掉
    """
    unique_tag = f"AUTO-TEST-{uuid.uuid4().hex[:8].upper()}"
    resp = admin_client.create_asset(
        asset_tag=unique_tag,
        name=f"Pytest Temp Laptop {unique_tag}",
        model_id=2,   # ThinkPad X1
        status_id=2,  # Ready to Deploy
    )
    assert resp.status_code == 200, f"前置造数失败: {resp.text}"
    body = resp.json()
    assert body.get("status") == "success", f"前置造数业务失败: {body}"
    asset = body["payload"]  # 含 id、asset_tag 等字段

    try:
        yield asset
    finally:
        # 无论用例成功还是中途 assert 崩溃，这里一定执行，防止数据库留脏数据
        admin_client.delete_asset(asset["id"])


