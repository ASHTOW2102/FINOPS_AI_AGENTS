"""Audit spot/preemptible workloads for missing interruption safeguards."""
from typing import Any


def audit(workloads: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for workload in workloads:
        name = workload.get("name", "<unknown>")
        on_spot_capacity = workload.get("on_spot_capacity", False)
        has_checkpointing = workload.get("has_checkpointing", False)
        has_fallback_pool = workload.get("has_fallback_pool", False)

        if on_spot_capacity and not has_checkpointing and not has_fallback_pool:
            findings.append({
                "severity": "high",
                "issue": f"Workload '{name}' runs on spot capacity with no checkpointing or fallback pool.",
            })
        elif on_spot_capacity and not has_checkpointing:
            findings.append({
                "severity": "medium",
                "issue": f"Workload '{name}' runs on spot capacity without checkpointing.",
            })
    return findings
