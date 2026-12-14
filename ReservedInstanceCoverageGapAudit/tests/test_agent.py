import unittest

from agent import audit


class TestReservedInstanceCoverageGapAudit(unittest.TestCase):
    def test_flags_long_steady_state_on_demand(self):
        findings = audit([{"name": "w1", "on_demand_hours_per_month": 700, "steady_state_months": 8}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_short_usage(self):
        findings = audit([{"name": "w1", "on_demand_hours_per_month": 700, "steady_state_months": 1}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_steady_state(self):
        findings = audit([{"name": "w1", "on_demand_hours_per_month": 250, "steady_state_months": 4}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
