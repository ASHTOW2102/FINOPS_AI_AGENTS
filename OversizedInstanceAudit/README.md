# OversizedInstanceAudit

Flags compute instances whose actual CPU/memory utilization is far below what their provisioned size would justify.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
