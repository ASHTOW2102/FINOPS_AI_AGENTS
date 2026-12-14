import unittest

from agent import audit


class TestUnattachedEBSVolumeAudit(unittest.TestCase):
    def test_flags_long_unattached_volume(self):
        findings = audit([{"id": "v1", "is_attached": False, "unattached_days": 45}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_attached(self):
        findings = audit([{"id": "v1", "is_attached": True, "unattached_days": 100}])
        self.assertEqual(findings, [])

    def test_medium_for_short_unattached(self):
        findings = audit([{"id": "v1", "is_attached": False, "unattached_days": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
