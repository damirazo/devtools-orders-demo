import unittest

import orders


class OrdersTest(unittest.TestCase):
    def setUp(self):
        self.db = orders.connect()
        self.addCleanup(self.db.close)

    def test_missing_order(self):
        self.assertEqual(orders.get_order(self.db, 42), [])

    def test_create_and_list(self):
        items = [("mug", 2), ("tea", 1)]
        order_id = orders.create_order(self.db, "request-1", items)
        self.assertEqual(orders.list_orders(self.db), [(order_id, items)])
