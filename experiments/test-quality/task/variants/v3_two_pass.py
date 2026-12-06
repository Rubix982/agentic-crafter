"""Nightly job: charge every user whose free trial has ended.

Rules:
1. Read users with repo.users_on_trial(): dicts with "id", "customer_id", "payment_method_id",
   "trial_ends_at" (an aware UTC datetime) and "price_cents".
2. Take the current time once, at the start, with datetime.now(timezone.utc). A user is due when
   trial_ends_at <= now; the others are counted as not_due and left alone.
3. For each due user, in order, create a PaymentIntent for price_cents in "usd", off-session and confirmed,
   with the idempotency key "trial-charge-<id>", the same on every attempt and every night, so a re-run
   cannot charge anyone twice.
4. If the PaymentIntent's status is "succeeded", repo.mark_charged(user_id, payment_intent_id); any other
   status (for example "requires_action"): repo.mark_failed(user_id, reason) with the status as the reason.
5. A CardError: repo.mark_failed(user_id, reason) with the error's code as the reason, then go on to the next user.
6. An APIConnectionError or RateLimitError: try again with the same key, at most 3 attempts in all, sleeping
   1 second after the first failure and 2 seconds after the second. If all 3 fail, leave the user unmarked
   (deferred to the next night) and go on.
7. Any other exception stops the run; users already processed stay marked.
8. Return {"charged": n, "failed": n, "deferred": n, "not_due": n}.
The module-level names stripe, time, datetime and timezone are part of its interface: tests may replace them.
"""
import time
from datetime import datetime, timezone

import stripe

# Variant 3: split due users first, then charge them; results collected, then counted.

BACKOFF_SECONDS = {1: 1, 2: 2}


def charge_expired_trials(repo):
    now = datetime.now(timezone.utc)
    users = list(repo.users_on_trial())
    due = [u for u in users if u["trial_ends_at"] <= now]
    results = []
    for user in due:
        params = dict(amount=user["price_cents"], currency="usd", customer=user["customer_id"],
                      payment_method=user["payment_method_id"], off_session=True, confirm=True,
                      idempotency_key=f"trial-charge-{user['id']}")
        result = "deferred"
        for attempt in (1, 2, 3):
            try:
                intent = stripe.PaymentIntent.create(**params)
            except stripe.error.CardError as err:
                repo.mark_failed(user["id"], err.code)
                result = "failed"
                break
            except (stripe.error.RateLimitError, stripe.error.APIConnectionError):
                if attempt in BACKOFF_SECONDS:
                    time.sleep(BACKOFF_SECONDS[attempt])
                continue
            if intent.status == "succeeded":
                repo.mark_charged(user["id"], intent.id)
                result = "charged"
            else:
                repo.mark_failed(user["id"], intent.status)
                result = "failed"
            break
        results.append(result)
    return {"charged": results.count("charged"), "failed": results.count("failed"),
            "deferred": results.count("deferred"), "not_due": len(users) - len(due)}
