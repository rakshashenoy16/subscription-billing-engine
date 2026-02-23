import unittest
from src.usage_aggregator import aggregate_usage


class TestUsageAggregator(unittest.TestCase):

    # Usage Aggregation Tests

    def test_multiple_usage_records(self):
        data = [
            {"subscription_id": "1", "usage_date": "2024-03-10", "data_used_gb": "5"},
            {"subscription_id": "1", "usage_date": "2024-03-15", "data_used_gb": "5"}
        ]
        result = aggregate_usage(data)
        self.assertEqual(result["1"], 10)

    def test_no_usage_records(self):
        result = aggregate_usage([])
        self.assertEqual(result, {})

    def test_invalid_usage_dates(self):
        data = [
            {"subscription_id": "1", "usage_date": "invalid-date", "data_used_gb": "5"}
        ]
        result = aggregate_usage(data)
        self.assertEqual(result, {})


if __name__ == "__main__":
    unittest.main()