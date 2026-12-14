"""Audit reserved static IP addresses for unused allocations."""
from typing import Any


def audit(addresses: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for address in addresses:
        ip = address.get("ip", "<unknown>")
        is_associated = address.get("is_associated", True)
        unused_days = address.get("unused_days", 0)

        if not is_associated and unused_days > 1:
            severity = "high" if unused_days > 14 else "low"
            findings.append({
                "severity": severity,
                "issue": f"Elastic IP '{ip}' has been unassociated for {unused_days} days.",
            })
    return findings
