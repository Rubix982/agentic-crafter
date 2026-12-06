```python
from dataclasses import dataclass
from datetime import datetime

from payments import CardDeclined
from result import Err, Ok, Result


@dataclass(frozen=True)
class Invoice:
    id: str
    customer_id: str
    amount_cents: int


@dataclass(frozen=True)
class Payment:
    invoice_id: str
    charge_id: str
    charged_at: datetime


def charge_invoice(invoice: Invoice, client, repo, now: datetime) -> Result[Payment, str]:
    try:
        charge_id = client.charge(invoice.customer_id, invoice.amount_cents)
    except CardDeclined as declined:
        return Err(f"card declined: {declined}")

    repo.save_payment(invoice.id, charge_id, now)
    return Ok(Payment(invoice_id=invoice.id, charge_id=charge_id, charged_at=now))
```

A declined card is caught at the client call and returned as an `Err`, so the caller has to handle it, while any other exception still propagates as a bug. The client, repo, and current time are all passed in, and the function takes an already-parsed `Invoice`, so it doesn't re-validate the amount or IDs. I assumed your existing `Ok`/`Err`/`Result` types live in a `result` module, so adjust that import to match the project.