# MultiCloudCostAnomalyAudit

Flags sudden day-over-day cost spikes in a cloud provider's billing feed that exceed normal variance.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
