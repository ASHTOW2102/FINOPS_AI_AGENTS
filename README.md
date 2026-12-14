# FINOPS_AI_AGENTS

Practical, self-contained Python agents that audit cloud spend and FinOps
hygiene — unattached resources, idle capacity, coverage gaps, and other
common sources of cloud cost leakage.

Every agent exposes a single `audit(...) -> list[dict[str, str]]` function
returning findings shaped like `{"severity": ..., "issue": ...}`, and ships
with its own tests.

## Agents

| Agent | Description |
| --- | --- |

| [S3LifecyclePolicyGapAudit](./S3LifecyclePolicyGapAudit) | Flags storage buckets that lack a lifecycle policy to transition or expire old objects, leaving stale data on expensive storage tiers. |
| [UnattachedEBSVolumeAudit](./UnattachedEBSVolumeAudit) | Flags block-storage volumes that are not attached to any running instance and are still accruing cost. |
| [IdleLoadBalancerAudit](./IdleLoadBalancerAudit) | Flags load balancers that have received negligible traffic over a sustained window but are still billed hourly. |
| [OversizedInstanceAudit](./OversizedInstanceAudit) | Flags compute instances whose actual CPU/memory utilization is far below what their provisioned size would justify. |
| [UnusedElasticIPAudit](./UnusedElasticIPAudit) | Flags reserved static IP addresses that are not associated with any running resource and are accruing idle charges. |
| [CrossRegionDataTransferCostAudit](./CrossRegionDataTransferCostAudit) | Flags services that are routinely transferring large volumes of data across regions, incurring avoidable egress charges. |
| [ReservedInstanceCoverageGapAudit](./ReservedInstanceCoverageGapAudit) | Flags steady-state compute usage that is running on costlier on-demand pricing instead of reserved/committed-use coverage. |
| [OrphanedSnapshotAudit](./OrphanedSnapshotAudit) | Flags disk snapshots whose source volume no longer exists, left accumulating storage cost indefinitely. |
| [SpotInstanceInterruptionRiskAudit](./SpotInstanceInterruptionRiskAudit) | Flags workloads running on spot/preemptible capacity without checkpointing or fallback, risking both cost-surprise and job loss. |
| [MultiCloudCostAnomalyAudit](./MultiCloudCostAnomalyAudit) | Flags sudden day-over-day cost spikes in a cloud provider's billing feed that exceed normal variance. |
## Getting started

```bash
cd <AgentName>
python -m unittest discover -s tests
```

Each agent folder contains:
- `agent.py` — the `audit()` function
- `README.md` — what it does and how to use it
- `tests/test_agent.py` — unit tests
