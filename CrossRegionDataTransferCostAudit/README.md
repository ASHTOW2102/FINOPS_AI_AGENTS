# CrossRegionDataTransferCostAudit

Flags services that are routinely transferring large volumes of data across regions, incurring avoidable egress charges.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
