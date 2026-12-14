import sqlite3

from app.db import find_product

POINT_RATE = 100  # 100円につき1ポイント


def calc_points(price: int) -> int:
    return price // POINT_RATE


def add_order_item(conn: sqlite3.Connection, product_id: int, category: str, price: int) -> int:
    if find_product(conn, product_id) is None:
        raise ValueError(f"product not found: {product_id}")
    cur = conn.execute(
        "INSERT INTO order_items (product_id, category, price, points) VALUES (?, ?, ?, ?)",
        (product_id, category, price, calc_points(price)),
    )
    conn.commit()
    return cur.lastrowid
