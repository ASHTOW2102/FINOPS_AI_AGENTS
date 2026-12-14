# SpotInstanceInterruptionRiskAudit

Flags workloads running on spot/preemptible capacity without checkpointing or fallback, risking both cost-surprise and job loss.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
