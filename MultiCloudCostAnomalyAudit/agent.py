"""Audit cloud billing feeds for sudden cost anomalies."""
from typing import Any


def audit(billing_days: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for day in billing_days:
        date = day.get("date", "<unknown>")
        cost = day.get("cost", 0)
        trailing_avg_cost = day.get("trailing_avg_cost")

        if not trailing_avg_cost:
            continue

        spike_ratio = cost / trailing_avg_cost
        if spike_ratio >= 2.0:
            findings.append({
                "severity": "high",
                "issue": f"Cost on {date} was {spike_ratio:.1f}x the trailing average.",
            })
        elif spike_ratio >= 1.5:
            findings.append({
                "severity": "medium",
                "issue": f"Cost on {date} was {spike_ratio:.1f}x the trailing average.",
            })
    return findings
