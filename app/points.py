import sqlite3

from app.db import find_product

POINT_RATE = 100  # 100円につき1ポイント


EXCLUDED_CATEGORIES = {"daily"}  # 日用品はポイント対象外


def is_excluded(category: str) -> bool:
    return category in EXCLUDED_CATEGORIES


def calc_points(category: str, price: int) -> int | None:
    if is_excluded(category):
        return None
    return price // POINT_RATE


def add_order_item(conn: sqlite3.Connection, product_id: int, category: str, price: int) -> int:
    if find_product(conn, product_id) is None:
        raise ValueError(f"product not found: {product_id}")
    cur = conn.execute(
        "INSERT INTO order_items (product_id, category, price, points) VALUES (?, ?, ?, ?)",
        (product_id, category, price, calc_points(category, price)),
    )
    conn.commit()
    return cur.lastrowid
