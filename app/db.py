import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

-- product_id に外部キーは張らない。販売を終えた商品は products から削除されるため
CREATE TABLE IF NOT EXISTS order_items (
    id         INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    category   TEXT NOT NULL,   -- 注文した時点の分類（food / daily）
    price      INTEGER NOT NULL,
    points     INTEGER          -- NULL はポイント対象外
);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def find_product(conn: sqlite3.Connection, product_id: int) -> sqlite3.Row | None:
    return conn.execute("SELECT id, name FROM products WHERE id = ?", (product_id,)).fetchone()
