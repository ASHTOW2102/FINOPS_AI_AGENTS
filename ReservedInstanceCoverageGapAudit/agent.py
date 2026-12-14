"""Audit steady-state compute usage for reserved-pricing coverage gaps."""
from typing import Any


def audit(usage: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for entry in usage:
        name = entry.get("name", "<unknown>")
        on_demand_hours_per_month = entry.get("on_demand_hours_per_month", 0)
        steady_state_months = entry.get("steady_state_months", 0)

        if steady_state_months >= 6 and on_demand_hours_per_month > 500:
            findings.append({
                "severity": "high",
                "issue": f"'{name}' has run steady-state on-demand for {steady_state_months} months with no reserved coverage.",
            })
        elif steady_state_months >= 3 and on_demand_hours_per_month > 200:
            findings.append({
                "severity": "medium",
                "issue": f"'{name}' shows {steady_state_months} months of steady-state on-demand usage.",
            })
    return findings
