"""Audit services for avoidable cross-region data-transfer cost."""
from typing import Any


def audit(services: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for service in services:
        name = service.get("name", "<unknown>")
        cross_region_gb_per_day = service.get("cross_region_gb_per_day", 0)
        has_same_region_alternative = service.get("has_same_region_alternative", False)

        if cross_region_gb_per_day > 100 and has_same_region_alternative:
            findings.append({
                "severity": "high",
                "issue": f"Service '{name}' transfers {cross_region_gb_per_day}GB/day cross-region despite a same-region option.",
            })
        elif cross_region_gb_per_day > 500:
            findings.append({
                "severity": "medium",
                "issue": f"Service '{name}' transfers {cross_region_gb_per_day}GB/day cross-region.",
            })
    return findings
