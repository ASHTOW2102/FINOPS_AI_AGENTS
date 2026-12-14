import unittest

from agent import audit


class TestSpotInstanceInterruptionRiskAudit(unittest.TestCase):
    def test_flags_unprotected_spot_workload(self):
        findings = audit([{"name": "w1", "on_spot_capacity": True, "has_checkpointing": False, "has_fallback_pool": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_protected(self):
        findings = audit([{"name": "w1", "on_spot_capacity": True, "has_checkpointing": True, "has_fallback_pool": True}])
        self.assertEqual(findings, [])

    def test_medium_with_fallback_but_no_checkpoint(self):
        findings = audit([{"name": "w1", "on_spot_capacity": True, "has_checkpointing": False, "has_fallback_pool": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
