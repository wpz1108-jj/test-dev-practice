import os
import pymysql


def get_asset_by_tag(asset_tag):
    conn = pymysql.connect(
        host="127.0.0.1",
        port=13306,
        user=os.getenv("SNIPEIT_DB_USER", "snipeit"),
        password=os.getenv("SNIPEIT_DB_PASS", ""),
        database=os.getenv("SNIPEIT_DB_NAME", "snipeit"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )
    try:
        with conn.cursor() as cursor:
            sql = """
                SELECT id, asset_tag, purchase_cost, status_id
                FROM assets
                WHERE asset_tag = %s
                  AND deleted_at IS NULL
            """
            cursor.execute(sql, (asset_tag,))
            return cursor.fetchone()
    finally:
        conn.close()


if __name__ == "__main__":
    row = get_asset_by_tag("ASSET-CSV-TEXTCOST")
    print("查库结果:", row)
    assert row is not None
    assert row["purchase_cost"] is None
    print("[PASS] 数据库直连核验通过！")
