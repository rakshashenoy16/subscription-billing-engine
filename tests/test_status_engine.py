import unittest
from src.status_engine import evaluate_status


class TestStatusEngine(unittest.TestCase):

    # Status Evaluation Tests

    def test_active_to_suspended_transition(self):
        result = evaluate_status("ACTIVE", 20, 10)
        self.assertEqual(result, "SUSPENDED")

    def test_suspended_to_active_transition(self):
        result = evaluate_status("SUSPENDED", 5, 10)
        self.assertEqual(result, "ACTIVE")

    def test_cancelled_status_unchanged(self):
        result = evaluate_status("CANCELLED", 100, 10)
        self.assertEqual(result, "CANCELLED")


if __name__ == "__main__":
    unittest.main()