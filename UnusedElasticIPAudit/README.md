# UnusedElasticIPAudit

Flags reserved static IP addresses that are not associated with any running resource and are accruing idle charges.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
