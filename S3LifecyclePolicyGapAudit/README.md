# S3LifecyclePolicyGapAudit

Flags storage buckets that lack a lifecycle policy to transition or expire old objects, leaving stale data on expensive storage tiers.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
