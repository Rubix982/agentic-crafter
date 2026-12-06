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
from collections import Counter
from datetime import datetime, timezone

import stripe

# Variant 2: helpers, an outcome per user, and the summary counted at the end.

TRANSIENT = (stripe.error.APIConnectionError, stripe.error.RateLimitError)
DELAYS = [1, 2]


def _create_intent(user):
    return stripe.PaymentIntent.create(
        amount=user["price_cents"],
        currency="usd",
        customer=user["customer_id"],
        payment_method=user["payment_method_id"],
        off_session=True,
        confirm=True,
        idempotency_key="trial-charge-%s" % user["id"],
    )


def _charge(repo, user):
    delays = list(DELAYS)
    while True:
        try:
            intent = _create_intent(user)
        except stripe.error.CardError as err:
            repo.mark_failed(user["id"], err.code)
            return "failed"
        except TRANSIENT:
            if not delays:
                return "deferred"
            time.sleep(delays.pop(0))
            continue
        if intent.status != "succeeded":
            repo.mark_failed(user["id"], intent.status)
            return "failed"
        repo.mark_charged(user["id"], intent.id)
        return "charged"


def charge_expired_trials(repo):
    now = datetime.now(timezone.utc)
    outcomes = Counter()
    for user in repo.users_on_trial():
        outcomes["not_due" if user["trial_ends_at"] > now else _charge(repo, user)] += 1
    return {k: outcomes[k] for k in ("charged", "failed", "deferred", "not_due")}
