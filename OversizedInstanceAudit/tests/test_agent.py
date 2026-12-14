import unittest

from agent import audit


class TestOversizedInstanceAudit(unittest.TestCase):
    def test_flags_severely_underused_instance(self):
        findings = audit([{"name": "i1", "avg_cpu_percent": 5, "avg_memory_percent": 10, "observation_days": 20}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_utilized(self):
        findings = audit([{"name": "i1", "avg_cpu_percent": 60, "avg_memory_percent": 70, "observation_days": 20}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_underuse(self):
        findings = audit([{"name": "i1", "avg_cpu_percent": 15, "avg_memory_percent": 50, "observation_days": 20}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
