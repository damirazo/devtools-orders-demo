import unittest

import orders


class OrdersTest(unittest.TestCase):
    def setUp(self):
        self.db = orders.connect()
        self.addCleanup(self.db.close)

    def test_missing_order(self):
        self.assertEqual(orders.get_order(self.db, 42), [])
