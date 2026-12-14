"""Audit disk snapshots for orphaned, source-less entries."""
from typing import Any


def audit(snapshots: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for snapshot in snapshots:
        snapshot_id = snapshot.get("id", "<unknown>")
        source_volume_exists = snapshot.get("source_volume_exists", True)
        age_days = snapshot.get("age_days", 0)

        if not source_volume_exists and age_days > 30:
            severity = "high" if age_days > 180 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Snapshot '{snapshot_id}' is orphaned (source volume gone) and {age_days} days old.",
            })
    return findings
