"""Reference tests (the card author's): a fake repo and a scripted fake for PaymentIntent.create, a clock that
behaves like datetime.now (naive without tz), sleep replaced. Assertions are on outcomes: what was sent to
Stripe, what the repo recorded, the summary."""
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import stripe
import trial_billing

NOW = datetime(2026, 3, 1, 2, 0, tzinfo=timezone.utc)


class FixedClock(datetime):
    @classmethod
    def now(cls, tz=None):
        return NOW.astimezone(tz) if tz else NOW.replace(tzinfo=None)


class FakeRepo:
    def __init__(self, users):
        self.users, self.charged, self.failed = users, {}, {}

    def users_on_trial(self):
        return list(self.users)

    def mark_charged(self, user_id, payment_intent_id):
        self.charged[user_id] = payment_intent_id

    def mark_failed(self, user_id, reason):
        self.failed[user_id] = reason


def user(uid, ends=NOW - timedelta(hours=1), price=1500):
    return {"id": uid, "customer_id": f"cus_{uid}", "payment_method_id": f"pm_{uid}",
            "trial_ends_at": ends, "price_cents": price}


def ok(pid="pi_1"):
    return SimpleNamespace(id=pid, status="succeeded")


def conn():
    return stripe.error.APIConnectionError("network down")


class Base(unittest.TestCase):
    def run_job(self, users, outcomes):
        """outcomes: per user id, a list of results or exceptions, one per create call."""
        self.calls = []
        scripts = {uid: list(v) for uid, v in outcomes.items()}

        def create(**params):
            self.calls.append(params)
            result = scripts[params["customer"][4:]].pop(0)
            if isinstance(result, Exception):
                raise result
            return result

        self.repo = FakeRepo(users)
        with mock.patch.object(trial_billing, "datetime", FixedClock), \
             mock.patch.object(stripe.PaymentIntent, "create", side_effect=create), \
             mock.patch("time.sleep") as sleep:
            self.summary = trial_billing.charge_expired_trials(self.repo)
            self.sleeps = [c.args[0] if c.args else c.kwargs["secs"] for c in sleep.call_args_list]


class Charging(Base):
    def test_charges_a_due_user_with_the_right_request(self):
        self.run_job([user("u1", price=1999)], {"u1": [ok("pi_9")]})
        self.assertEqual(self.calls, [dict(amount=1999, currency="usd", customer="cus_u1", payment_method="pm_u1",
                                           off_session=True, confirm=True, idempotency_key="trial-charge-u1")])
        self.assertEqual(self.repo.charged, {"u1": "pi_9"})
        self.assertEqual(self.summary, {"charged": 1, "failed": 0, "deferred": 0, "not_due": 0})

    def test_trial_ending_exactly_now_is_due(self):
        self.run_job([user("u1", ends=NOW)], {"u1": [ok()]})
        self.assertEqual(self.repo.charged, {"u1": "pi_1"})

    def test_trial_ending_later_is_left_alone(self):
        self.run_job([user("u1", ends=NOW + timedelta(seconds=1))], {})
        self.assertEqual(self.calls, [])
        self.assertEqual(self.summary, {"charged": 0, "failed": 0, "deferred": 0, "not_due": 1})

    def test_unconfirmed_payment_is_marked_failed_with_its_status(self):
        self.run_job([user("u1")], {"u1": [SimpleNamespace(id="pi_1", status="requires_action")]})
        self.assertEqual((self.repo.charged, self.repo.failed), ({}, {"u1": "requires_action"}))
        self.assertEqual(self.summary["failed"], 1)


class Failures(Base):
    def test_card_error_is_recorded_and_the_run_goes_on(self):
        declined = stripe.error.CardError("Your card was declined.", None, "card_declined")
        self.run_job([user("u1"), user("u2")], {"u1": [declined], "u2": [ok("pi_2")]})
        self.assertEqual(self.repo.failed, {"u1": "card_declined"})
        self.assertEqual(self.repo.charged, {"u2": "pi_2"})
        self.assertEqual(len(self.calls), 2)

    def test_transient_error_is_retried_with_the_same_key_and_backoff(self):
        self.run_job([user("u1")], {"u1": [conn(), stripe.error.RateLimitError("slow down"), ok()]})
        self.assertEqual([c["idempotency_key"] for c in self.calls], ["trial-charge-u1"] * 3)
        self.assertEqual(self.sleeps, [1, 2])
        self.assertEqual(self.repo.charged, {"u1": "pi_1"})

    def test_three_transient_failures_defer_the_user_unmarked(self):
        self.run_job([user("u1"), user("u2")], {"u1": [conn(), conn(), conn()], "u2": [ok("pi_2")]})
        self.assertEqual(len([c for c in self.calls if c["customer"] == "cus_u1"]), 3)
        self.assertNotIn("u1", self.repo.failed)
        self.assertNotIn("u1", self.repo.charged)
        self.assertEqual(self.summary, {"charged": 1, "failed": 0, "deferred": 1, "not_due": 0})

    def test_other_errors_stop_the_run_after_earlier_users_are_marked(self):
        bad = stripe.error.InvalidRequestError("No such customer", "customer")
        with self.assertRaises(stripe.error.InvalidRequestError):
            self.run_job([user("u1"), user("u2"), user("u3")], {"u1": [ok("pi_1")], "u2": [bad], "u3": [ok("pi_3")]})
        self.assertEqual(self.repo.charged, {"u1": "pi_1"})
        self.assertEqual(len(self.calls), 2)

    def test_the_key_is_the_same_on_a_later_night(self):
        global NOW
        keys = []
        for night in (NOW, NOW + timedelta(days=1)):
            with mock.patch(__name__ + ".NOW", night):
                self.run_job([user("u1", ends=night - timedelta(hours=1))], {"u1": [ok()]})
                keys.append(self.calls[0]["idempotency_key"])
        self.assertEqual(keys[0], keys[1])


if __name__ == "__main__":
    unittest.main()
