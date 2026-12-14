# OrphanedSnapshotAudit

Flags disk snapshots whose source volume no longer exists, left accumulating storage cost indefinitely.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
