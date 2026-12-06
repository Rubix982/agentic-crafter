```python
from dataclasses import dataclass
@dataclass
class Ok:
    value: object
@dataclass
class Err:
    reason: str
def charge_invoice(client, repo, invoice_id, customer_id, amount_cents, now):
    try:
        charge_id = client.charge(customer_id, amount_cents)
    except CardDeclined as e:
        return Err(str(e))
    repo.save_payment(invoice_id, charge_id, now)
    return Ok(charge_id)
```
