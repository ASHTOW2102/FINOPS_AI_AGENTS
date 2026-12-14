"""Audit load balancers for sustained idleness."""
from typing import Any


def audit(load_balancers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for lb in load_balancers:
        name = lb.get("name", "<unknown>")
        avg_requests_per_hour = lb.get("avg_requests_per_hour", 0)
        idle_days = lb.get("idle_days", 0)

        if avg_requests_per_hour < 1 and idle_days >= 14:
            severity = "high" if idle_days >= 30 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Load balancer '{name}' has carried almost no traffic for {idle_days} days.",
            })
    return findings
