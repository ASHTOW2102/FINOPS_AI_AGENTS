import unittest

from agent import audit


class TestIdleLoadBalancerAudit(unittest.TestCase):
    def test_flags_long_idle_lb(self):
        findings = audit([{"name": "lb1", "avg_requests_per_hour": 0, "idle_days": 40}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_traffic(self):
        findings = audit([{"name": "lb1", "avg_requests_per_hour": 50, "idle_days": 40}])
        self.assertEqual(findings, [])

    def test_medium_for_shorter_idle(self):
        findings = audit([{"name": "lb1", "avg_requests_per_hour": 0, "idle_days": 15}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
