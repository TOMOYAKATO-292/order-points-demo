import unittest

from app.db import connect
from app.points import add_order_item


class AddOrderItemTest(unittest.TestCase):
    def setUp(self):
        self.conn = connect(":memory:")
        self.addCleanup(self.conn.close)
        self.conn.executemany("INSERT INTO products VALUES (?, ?)", [(1, "おにぎり"), (2, "ティッシュ")])

    def points_of(self, item_id):
        return self.conn.execute("SELECT points FROM order_items WHERE id = ?", (item_id,)).fetchone()["points"]

    def test_food_earns_points(self):
        self.assertEqual(self.points_of(add_order_item(self.conn, 1, "food", 1000)), 10)

    def test_daily_goods_earn_no_points(self):
        self.assertIsNone(self.points_of(add_order_item(self.conn, 2, "daily", 2000)))

    def test_unknown_product_is_rejected(self):
        with self.assertRaises(ValueError):
            add_order_item(self.conn, 99, "food", 1000)


if __name__ == "__main__":
    unittest.main()
