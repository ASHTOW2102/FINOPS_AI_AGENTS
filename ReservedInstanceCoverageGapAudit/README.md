# ReservedInstanceCoverageGapAudit

Flags steady-state compute usage that is running on costlier on-demand pricing instead of reserved/committed-use coverage.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
