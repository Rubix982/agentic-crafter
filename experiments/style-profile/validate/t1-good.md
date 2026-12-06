```python
from dataclasses import dataclass
@dataclass(frozen=True)
class Order:
    id: str
def parse_row(r):
    return Ok(Order(r["id"])) if r.get("id") else Err("no id")
```
