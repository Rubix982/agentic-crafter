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

# Variant 1: keyword arguments for the repo calls and for datetime.now; parameters in another order.


def charge_expired_trials(repo):
    now = datetime.now(tz=timezone.utc)
    summary = {"charged": 0, "failed": 0, "deferred": 0, "not_due": 0}
    for user in repo.users_on_trial():
        if not user["trial_ends_at"] <= now:
            summary["not_due"] += 1
            continue
        intent, attempts = None, 0
        while True:
            attempts += 1
            try:
                intent = stripe.PaymentIntent.create(
                    idempotency_key="trial-charge-" + str(user["id"]),
                    confirm=True,
                    off_session=True,
                    payment_method=user["payment_method_id"],
                    customer=user["customer_id"],
                    currency="usd",
                    amount=user["price_cents"],
                )
            except stripe.error.CardError as err:
                repo.mark_failed(user_id=user["id"], reason=err.code)
                summary["failed"] += 1
            except (stripe.error.APIConnectionError, stripe.error.RateLimitError):
                if attempts < 3:
                    time.sleep(attempts)
                    continue
                summary["deferred"] += 1
            else:
                if intent.status == "succeeded":
                    repo.mark_charged(user_id=user["id"], payment_intent_id=intent.id)
                    summary["charged"] += 1
                else:
                    repo.mark_failed(user_id=user["id"], reason=intent.status)
                    summary["failed"] += 1
            break
    return summary
