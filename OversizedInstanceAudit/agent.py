"""Audit compute instances for persistent oversizing."""
from typing import Any


def audit(instances: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for instance in instances:
        name = instance.get("name", "<unknown>")
        avg_cpu_percent = instance.get("avg_cpu_percent", 100)
        avg_memory_percent = instance.get("avg_memory_percent", 100)
        observation_days = instance.get("observation_days", 0)

        if avg_cpu_percent < 10 and avg_memory_percent < 20 and observation_days >= 14:
            findings.append({
                "severity": "high",
                "issue": f"Instance '{name}' is averaging under 10% CPU and 20% memory over {observation_days} days.",
            })
        elif avg_cpu_percent < 20 and observation_days >= 14:
            findings.append({
                "severity": "medium",
                "issue": f"Instance '{name}' is averaging under 20% CPU over {observation_days} days.",
            })
    return findings
