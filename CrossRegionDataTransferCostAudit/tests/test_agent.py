import unittest

from agent import audit


class TestCrossRegionDataTransferCostAudit(unittest.TestCase):
    def test_flags_avoidable_transfer(self):
        findings = audit([{"name": "s1", "cross_region_gb_per_day": 200, "has_same_region_alternative": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_small_transfer(self):
        findings = audit([{"name": "s1", "cross_region_gb_per_day": 10, "has_same_region_alternative": False}])
        self.assertEqual(findings, [])

    def test_medium_for_large_unavoidable_transfer(self):
        findings = audit([{"name": "s1", "cross_region_gb_per_day": 600, "has_same_region_alternative": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
