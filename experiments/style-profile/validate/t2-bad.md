```python
import json
def export_report(rows, fmt="csv"):
    return json.dumps(rows) if fmt == "json" else "x"
```
