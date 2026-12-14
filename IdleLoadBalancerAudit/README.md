# IdleLoadBalancerAudit

Flags load balancers that have received negligible traffic over a sustained window but are still billed hourly.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
