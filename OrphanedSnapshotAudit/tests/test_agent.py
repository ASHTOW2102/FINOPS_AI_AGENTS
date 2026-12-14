import unittest

from agent import audit


class TestOrphanedSnapshotAudit(unittest.TestCase):
    def test_flags_old_orphaned_snapshot(self):
        findings = audit([{"id": "s1", "source_volume_exists": False, "age_days": 200}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_source_exists(self):
        findings = audit([{"id": "s1", "source_volume_exists": True, "age_days": 400}])
        self.assertEqual(findings, [])

    def test_medium_for_recently_orphaned(self):
        findings = audit([{"id": "s1", "source_volume_exists": False, "age_days": 45}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
