import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stock_staffing_planning as m
class PlanTests(unittest.TestCase):
    def test_shortage_and_extra_staff(self):
        result = m.plan(20, stock=12, staff=2, units_per_person=8)
        self.assertEqual(result["order_units"], 8)
        self.assertEqual(result["people_needed"], 3)
        self.assertEqual(result["extra_staff"], 1)

    def test_enough_stock_orders_nothing(self):
        result = m.plan(5, stock=9, staff=4, units_per_person=8)
        self.assertEqual(result["order_units"], 0)
        self.assertEqual(result["extra_staff"], 0)

    def test_zero_capacity_is_rejected(self):
        with self.assertRaises(ValueError):
            m.plan(5, stock=1, staff=1, units_per_person=0)
