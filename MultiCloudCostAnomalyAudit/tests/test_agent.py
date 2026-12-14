import unittest

from agent import audit


class TestMultiCloudCostAnomalyAudit(unittest.TestCase):
    def test_flags_large_spike(self):
        findings = audit([{"date": "2026-01-01", "cost": 300, "trailing_avg_cost": 100}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_normal_variance(self):
        findings = audit([{"date": "2026-01-01", "cost": 110, "trailing_avg_cost": 100}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_spike(self):
        findings = audit([{"date": "2026-01-01", "cost": 160, "trailing_avg_cost": 100}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
