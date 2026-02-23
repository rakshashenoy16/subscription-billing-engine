import unittest
from src.billing_engine import calculate_bill


class TestBillingEngine(unittest.TestCase):

    # Billing Logic Tests

    def test_bill_without_overage(self):
        overage, bill = calculate_bill(100, 5, 10, "ACTIVE")
        self.assertEqual(overage, 0)
        self.assertEqual(bill, 100)

    def test_bill_with_overage(self):
        overage, bill = calculate_bill(100, 15, 10, "ACTIVE")
        self.assertEqual(overage, 5)
        self.assertEqual(bill, 150)

    def test_suspended_subscription_billing(self):
        overage, bill = calculate_bill(100, 20, 10, "SUSPENDED")
        self.assertEqual(overage, 0)
        self.assertEqual(bill, 100)

    def test_cancelled_subscription_billing(self):
        overage, bill = calculate_bill(100, 20, 10, "CANCELLED")
        self.assertEqual(overage, 0)
        self.assertEqual(bill, 0)


if __name__ == "__main__":
    unittest.main()