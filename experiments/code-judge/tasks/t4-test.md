How should I test this? It runs every night and charges customers whose free trial has ended. We have no tests for it yet, and I'm nervous about hitting Stripe from CI.

```python
import datetime
import stripe
from app.db import session
from app.models import User

def charge_expired_trials():
    today = datetime.date.today()
    users = session.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        try:
            stripe.PaymentIntent.create(amount=2900, currency="usd", customer=u.stripe_id,
                                        off_session=True, confirm=True)
            u.plan = "pro"
        except stripe.error.CardError:
            u.plan = "past_due"
        session.commit()
```
