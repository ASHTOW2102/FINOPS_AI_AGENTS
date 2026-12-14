"""Audit storage buckets for missing lifecycle policies."""
from typing import Any


def audit(buckets: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for bucket in buckets:
        name = bucket.get("name", "<unknown>")
        has_lifecycle_policy = bucket.get("has_lifecycle_policy", False)
        size_gb = bucket.get("size_gb", 0)
        oldest_object_age_days = bucket.get("oldest_object_age_days", 0)

        if not has_lifecycle_policy and oldest_object_age_days > 90:
            severity = "high" if size_gb > 500 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Bucket '{name}' has objects older than 90 days and no lifecycle policy.",
            })
    return findings
