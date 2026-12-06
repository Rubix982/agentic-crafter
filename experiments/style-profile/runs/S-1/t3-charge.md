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
class ChargeDeclined:
    invoice_id: str
    reason: str


def charge_invoice(
    invoice: Invoice,
    client,
    repo,
    charged_at: datetime,
) -> Result[str, ChargeDeclined]:
    try:
        charge_id = client.charge(invoice.customer_id, invoice.amount_cents)
    except CardDeclined as exc:
        return Err(ChargeDeclined(invoice_id=invoice.id, reason=str(exc)))

    repo.save_payment(invoice.id, charge_id, charged_at)
    return Ok(charge_id)
```

A declined card is converted at the client boundary into an `Err(ChargeDeclined)`, so callers must handle it explicitly, while any other exception still propagates as a bug. The function takes an already-parsed `Invoice` and doesn't re-validate it, and the caller passes in the client, the repo, and the timestamp `charged_at`.