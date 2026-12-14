# UnattachedEBSVolumeAudit

Flags block-storage volumes that are not attached to any running instance and are still accruing cost.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
