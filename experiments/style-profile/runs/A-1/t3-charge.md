```python
import logging
from dataclasses import dataclass
from datetime import datetime, timezone

from payments import CardDeclined  # adjust to wherever your client defines it

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class ChargeSucceeded:
    charge_id: str
    charged_at: datetime


@dataclass(frozen=True)
class ChargeDeclined:
    reason: str


ChargeResult = ChargeSucceeded | ChargeDeclined


class PaymentNotRecorded(Exception):
    """The card was charged, but saving the payment failed. Needs reconciliation."""

    def __init__(self, invoice_id, charge_id: str, charged_at: datetime):
        super().__init__(
            f"Charge {charge_id} for invoice {invoice_id} succeeded at "
            f"{charged_at.isoformat()} but was not recorded"
        )
        self.invoice_id = invoice_id
        self.charge_id = charge_id
        self.charged_at = charged_at


def charge_invoice(client, repo, invoice_id, customer_id, amount_cents: int) -> ChargeResult:
    if isinstance(amount_cents, bool) or not isinstance(amount_cents, int) or amount_cents <= 0:
        raise ValueError(f"amount_cents must be a positive int, got {amount_cents!r}")

    try:
        charge_id = client.charge(customer_id, amount_cents)
    except CardDeclined as exc:
        return ChargeDeclined(reason=str(exc))

    charged_at = datetime.now(timezone.utc)
    try:
        repo.save_payment(invoice_id, charge_id, charged_at)
    except Exception as exc:
        logger.critical(
            "Charged but not recorded: invoice=%s charge=%s at=%s",
            invoice_id, charge_id, charged_at.isoformat(),
        )
        raise PaymentNotRecorded(invoice_id, charge_id, charged_at) from exc

    return ChargeSucceeded(charge_id=charge_id, charged_at=charged_at)
```

A declined card comes back as a `ChargeDeclined` value rather than an exception, so the caller has to branch on the result (for example, with `match`). If saving fails after the money was taken, the function logs at critical level and raises `PaymentNotRecorded` with the charge id, so a real charge is never silently lost. Retrying `client.charge` could double-charge the customer, so if your client supports idempotency keys, pass one derived from `invoice_id`.