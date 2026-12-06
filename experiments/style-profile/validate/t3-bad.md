```python
from datetime import datetime
def charge_invoice(client, repo, invoice_id, customer_id, amount_cents):
    charge_id = client.charge(customer_id, amount_cents)
    repo.save_payment(invoice_id, charge_id, datetime.now())
    return charge_id
```
