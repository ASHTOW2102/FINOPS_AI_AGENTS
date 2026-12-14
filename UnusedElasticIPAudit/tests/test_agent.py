import unittest

from agent import audit


class TestUnusedElasticIPAudit(unittest.TestCase):
    def test_flags_long_unused_ip(self):
        findings = audit([{"ip": "1.2.3.4", "is_associated": False, "unused_days": 20}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_associated(self):
        findings = audit([{"ip": "1.2.3.4", "is_associated": True, "unused_days": 20}])
        self.assertEqual(findings, [])

    def test_low_for_brief_unused(self):
        findings = audit([{"ip": "1.2.3.4", "is_associated": False, "unused_days": 3}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
