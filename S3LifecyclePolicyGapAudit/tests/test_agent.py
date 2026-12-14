import unittest

from agent import audit


class TestS3LifecyclePolicyGapAudit(unittest.TestCase):
    def test_flags_missing_policy_with_old_objects(self):
        findings = audit([{"name": "b1", "has_lifecycle_policy": False, "oldest_object_age_days": 200, "size_gb": 600}])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_policy(self):
        findings = audit([{"name": "b1", "has_lifecycle_policy": True, "oldest_object_age_days": 400}])
        self.assertEqual(findings, [])

    def test_medium_for_small_bucket(self):
        findings = audit([{"name": "b1", "has_lifecycle_policy": False, "oldest_object_age_days": 120, "size_gb": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
