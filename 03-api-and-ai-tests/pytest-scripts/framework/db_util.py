import pymysql


class SnipeDB:
    """代码版 Navicat：只负责直连 MariaDB 查库，给用例做落库核验"""

    def __init__(self, host, port, user, password, database):
        self.conn = pymysql.connect(
            host=host,
            port=int(port),
            user=user,
            password=password,
            database=database,
            charset="utf8mb4",
            autocommit=True,  # 每次查询都读到数据库最新已提交状态，避免重复读快照看不到接口刚改完的数据
            cursorclass=pymysql.cursors.DictCursor,
        )

    def fetch_one(self, sql, params=()):
        with self.conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchone()

    def get_asset_by_id(self, asset_id):
        sql = """
            SELECT id, asset_tag, name, status_id, assigned_to, purchase_cost, deleted_at
            FROM assets
            WHERE id = %s
        """
        return self.fetch_one(sql, (asset_id,))

    def get_asset_by_tag(self, asset_tag):
        sql = """
            SELECT id, asset_tag, name, status_id, assigned_to, purchase_cost, deleted_at
            FROM assets
            WHERE asset_tag = %s AND deleted_at IS NULL
        """
        return self.fetch_one(sql, (asset_tag,))

    def close(self):
        if self.conn and self.conn.open:
            self.conn.close()
