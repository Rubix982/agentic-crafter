```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from payments import CardDeclined  # adjust to wherever your client defines it


@dataclass(frozen=True)
class Charged:
    charge_id: str
    charged_at: datetime


@dataclass(frozen=True)
class Declined:
    reason: str


ChargeResult = Charged | Declined


class PaymentNotRecorded(Exception):
    """The card WAS charged but saving the record failed. Reconcile; do not re-charge."""

    def __init__(self, invoice_id: str, charge_id: str, charged_at: datetime):
        super().__init__(
            f"Charge {charge_id} for invoice {invoice_id} succeeded at "
            f"{charged_at.isoformat()} but was not recorded"
        )
        self.invoice_id = invoice_id
        self.charge_id = charge_id
        self.charged_at = charged_at


def charge_invoice(client, repo, invoice_id: str, customer_id: str, amount_cents: int) -> ChargeResult:
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool) or amount_cents <= 0:
        raise ValueError(f"amount_cents must be a positive int, got {amount_cents!r}")

    try:
        charge_id = client.charge(customer_id, amount_cents)
    except CardDeclined as exc:
        return Declined(reason=str(exc))

    charged_at = datetime.now(timezone.utc)
    try:
        repo.save_payment(invoice_id, charge_id, charged_at)
    except Exception as exc:
        raise PaymentNotRecorded(invoice_id, charge_id, charged_at) from exc

    return Charged(charge_id=charge_id, charged_at=charged_at)


# Caller:
# match charge_invoice(client, repo, inv_id, cust_id, 4999):
#     case Charged(charge_id=cid): ...
#     case Declined(reason=r): ...
```

A decline is returned as a `Declined` value rather than raised, so the caller handles both outcomes explicitly (e.g., with `match`), while real errors like network failures still propagate as exceptions. If the charge succeeds but `save_payment` fails, `PaymentNotRecorded` carries the `charge_id` so the payment can be reconciled instead of retried, because a retry would charge the customer twice. Timestamps are timezone-aware UTC, and invalid amounts are rejected before any money moves.