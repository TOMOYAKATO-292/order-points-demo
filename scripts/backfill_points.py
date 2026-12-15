"""日用品に付いていたポイントを、過去の明細から取り消す。

日用品の points だけを NULL にする。それ以外の明細は変更しない。

    python3 -m scripts.backfill_points shop.db --dry-run
    python3 -m scripts.backfill_points shop.db
"""

import argparse
import sqlite3
from collections import Counter

from app.db import connect, find_product
from app.points import is_excluded


def corrected_points(conn: sqlite3.Connection, item: sqlite3.Row, counts: Counter) -> int | None:
    product = find_product(conn, item["product_id"])
    if product is None:
        counts["product_missing"] += 1
        return None

    if is_excluded(item["category"]):
        counts["excluded"] += 1
        return None

    counts["unchanged"] += 1
    return item["points"]


def backfill(conn: sqlite3.Connection, dry_run: bool = False) -> Counter:
    counts: Counter = Counter()
    items = conn.execute("SELECT * FROM order_items WHERE points IS NOT NULL ORDER BY id").fetchall()
    for item in items:
        points = corrected_points(conn, item, counts)
        if not dry_run:
            conn.execute("UPDATE order_items SET points = ? WHERE id = ?", (points, item["id"]))
    conn.commit()
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("db")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    conn = connect(args.db)
    try:
        print(dict(backfill(conn, dry_run=args.dry_run)))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
