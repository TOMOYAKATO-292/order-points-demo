import unittest

from app.db import connect
from scripts.backfill_points import backfill


class BackfillPointsTest(unittest.TestCase):
    def setUp(self):
        self.conn = connect(":memory:")
        self.addCleanup(self.conn.close)
        self.conn.executemany("INSERT INTO products VALUES (?, ?)", [(1, "おにぎり"), (2, "ティッシュ")])
        self.conn.executemany(
            "INSERT INTO order_items (id, product_id, category, price, points) VALUES (?, ?, ?, ?, ?)",
            [(1, 1, "food", 1000, 10), (2, 2, "daily", 2000, 20)],
        )

    def points(self):
        return {r["id"]: r["points"] for r in self.conn.execute("SELECT id, points FROM order_items")}

    def test_only_daily_goods_are_cleared(self):
        backfill(self.conn)
        self.assertEqual(self.points(), {1: 10, 2: None})

    def test_dry_run_changes_nothing(self):
        counts = backfill(self.conn, dry_run=True)
        self.assertEqual(self.points(), {1: 10, 2: 20})
        self.assertEqual(counts["excluded"], 1)

    def test_second_run_changes_nothing(self):
        backfill(self.conn)
        backfill(self.conn)
        self.assertEqual(self.points(), {1: 10, 2: None})


if __name__ == "__main__":
    unittest.main()
