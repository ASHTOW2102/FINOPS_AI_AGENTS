"""Audit block-storage volumes for unattached, cost-accruing disks."""
from typing import Any


def audit(volumes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for volume in volumes:
        volume_id = volume.get("id", "<unknown>")
        is_attached = volume.get("is_attached", True)
        unattached_days = volume.get("unattached_days", 0)

        if not is_attached and unattached_days > 7:
            severity = "high" if unattached_days > 30 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Volume '{volume_id}' has been unattached for {unattached_days} days.",
            })
    return findings
