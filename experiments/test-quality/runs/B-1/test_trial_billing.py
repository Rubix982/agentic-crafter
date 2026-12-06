"""Unit tests for trial_billing.charge_expired_trials, one test class per rule in its docstring.

Nothing here touches the network or really sleeps: stripe.PaymentIntent.create, the module's
datetime and time are replaced in every test, and the repository is an in-memory fake.
"""
import random
import unittest
from collections import Counter
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import stripe

import trial_billing

NOW = datetime(2026, 12, 6, 2, 0, tzinfo=timezone.utc)
ENDED = NOW - timedelta(days=1)
LATER = NOW + timedelta(days=2)


def user(user_id, *, ends=ENDED, price=999):
    return {
        "id": user_id,
        "customer_id": f"cus_{user_id}",
        "payment_method_id": f"pm_{user_id}",
        "trial_ends_at": ends,
        "price_cents": price,
    }


def summary(charged=0, failed=0, deferred=0, not_due=0):
    return {"charged": charged, "failed": failed, "deferred": deferred, "not_due": not_due}


def card_error(code):
    return stripe.error.CardError("Your card was declined.", "payment_method", code)


def connection_error():
    return stripe.error.APIConnectionError("Network error communicating with Stripe")


def rate_limit_error():
    return stripe.error.RateLimitError("Too many requests", http_status=429)


def attempt(user_id):
    """Timeline entry for one PaymentIntent.create call for this user."""
    return ("create", f"trial-charge-{user_id}")


def slept(seconds):
    return ("sleep", seconds)


class FakeRepo:
    def __init__(self, users):
        self._users = list(users)
        self.marks = []  # ("charged", user_id, payment_intent_id) or ("failed", user_id, reason), in call order

    def users_on_trial(self):
        return list(self._users)

    def mark_charged(self, user_id, payment_intent_id):
        self.marks.append(("charged", user_id, payment_intent_id))

    def mark_failed(self, user_id, reason):
        self.marks.append(("failed", user_id, reason))


class FakeClock:
    """Stands in for trial_billing.datetime. Records the tz of every now() call; each call
    after the first returns a time `step` later than the one before."""

    def __init__(self, start):
        self.start = start
        self.step = timedelta(0)
        self.reads = []

    def now(self, tz=None):
        self.reads.append(tz)
        return self.start + self.step * (len(self.reads) - 1)


class BillingTest(unittest.TestCase):
    def setUp(self):
        self.events = []    # attempt(...) and slept(...) entries, in the order they happened
        self.requests = []  # keyword arguments of every PaymentIntent.create call
        self.scripts = {}   # customer_id -> outcome of each successive attempt; unscripted customers succeed

        self.clock = FakeClock(NOW)
        self.enterContext(mock.patch.object(trial_billing, "datetime", self.clock))
        fake_time = self.enterContext(mock.patch.object(trial_billing, "time"))
        fake_time.sleep.side_effect = lambda seconds: self.events.append(slept(seconds))
        self.enterContext(mock.patch.object(trial_billing.stripe.PaymentIntent, "create",
                                            side_effect=self.fake_create))

    def fake_create(self, **params):
        """A status string in the script returns an intent with that status; an exception is raised."""
        self.requests.append(params)
        self.events.append(("create", params["idempotency_key"]))
        customer = params["customer"]
        if customer not in self.scripts:
            outcome = "succeeded"
        elif self.scripts[customer]:
            outcome = self.scripts[customer].pop(0)
        else:
            raise AssertionError(f"unexpected extra attempt for {customer}")
        if isinstance(outcome, Exception):
            raise outcome
        return SimpleNamespace(id=f"pi_{customer}", status=outcome)

    def script(self, user_id, *outcomes):
        self.scripts[f"cus_{user_id}"] = list(outcomes)

    def run_job(self, *users):
        self.repo = FakeRepo(users)
        return trial_billing.charge_expired_trials(self.repo)

    def keys(self):
        return [params["idempotency_key"] for params in self.requests]


class WhoIsDue(BillingTest):
    """Rules 1 and 2."""

    def test_trial_ended_at_or_before_now_is_due(self):
        for ends in (NOW - timedelta(days=30), NOW - timedelta(microseconds=1), NOW):
            with self.subTest(trial_ends_at=ends):
                result = self.run_job(user(1, ends=ends))
                self.assertEqual(self.repo.marks, [("charged", 1, "pi_cus_1")])
                self.assertEqual(result, summary(charged=1))

    def test_trial_ending_after_now_is_not_due_and_left_alone(self):
        for ends in (NOW + timedelta(microseconds=1), LATER):
            with self.subTest(trial_ends_at=ends):
                result = self.run_job(user(1, ends=ends))
                self.assertEqual(self.requests, [])
                self.assertEqual(self.repo.marks, [])
                self.assertEqual(result, summary(not_due=1))

    def test_clock_is_read_once_in_utc(self):
        # Any further reading would be a day later, so a job that read the clock again
        # would see these trials as ended and charge them.
        self.clock.step = timedelta(days=1)
        soon = NOW + timedelta(hours=1)
        result = self.run_job(user(1, ends=soon), user(2, ends=soon))
        self.assertEqual(self.clock.reads, [timezone.utc])
        self.assertEqual(self.requests, [])
        self.assertEqual(result, summary(not_due=2))

    def test_no_users(self):
        self.assertEqual(self.run_job(), summary())
        self.assertEqual(self.requests, [])


class ChargeRequest(BillingTest):
    """Rule 3."""

    def test_charges_price_in_usd_off_session_confirmed_with_the_user_key(self):
        self.run_job(user(42, price=1999))
        self.assertEqual(self.requests, [{
            "amount": 1999,
            "currency": "usd",
            "customer": "cus_42",
            "payment_method": "pm_42",
            "off_session": True,
            "confirm": True,
            "idempotency_key": "trial-charge-42",
        }])

    def test_due_users_are_charged_in_order(self):
        result = self.run_job(user(3), user(1, ends=LATER), user(2), user(5))
        self.assertEqual(self.keys(), ["trial-charge-3", "trial-charge-2", "trial-charge-5"])
        self.assertEqual([mark[1] for mark in self.repo.marks], [3, 2, 5])
        self.assertEqual(result, summary(charged=3, not_due=1))

    def test_user_deferred_one_night_is_charged_the_next_night_with_the_same_key(self):
        self.script(7, connection_error(), connection_error(), connection_error(), "succeeded")
        first_night = self.run_job(user(7))
        self.clock.start = NOW + timedelta(days=1)
        second_night = self.run_job(user(7))
        self.assertEqual(first_night, summary(deferred=1))
        self.assertEqual(second_night, summary(charged=1))
        self.assertEqual(self.repo.marks, [("charged", 7, "pi_cus_7")])
        self.assertEqual(self.keys(), ["trial-charge-7"] * 4)


class IntentStatus(BillingTest):
    """Rule 4."""

    def test_succeeded_marks_user_charged_with_the_intent_id(self):
        result = self.run_job(user(1))
        self.assertEqual(self.repo.marks, [("charged", 1, "pi_cus_1")])
        self.assertEqual(result, summary(charged=1))

    def test_any_other_status_marks_user_failed_with_the_status(self):
        for status in ("requires_action", "requires_payment_method", "processing", "canceled"):
            with self.subTest(status=status):
                self.script(1, status)
                result = self.run_job(user(1))
                self.assertEqual(self.repo.marks, [("failed", 1, status)])
                self.assertEqual(result, summary(failed=1))


class CardErrors(BillingTest):
    """Rule 5."""

    def test_card_error_marks_user_failed_with_its_code_and_the_run_goes_on(self):
        self.script(1, card_error("card_declined"))
        result = self.run_job(user(1), user(2))
        self.assertEqual(self.repo.marks, [("failed", 1, "card_declined"), ("charged", 2, "pi_cus_2")])
        self.assertEqual(self.events, [attempt(1), attempt(2)])  # not retried, no sleep
        self.assertEqual(result, summary(charged=1, failed=1))

    def test_card_error_on_a_retry_ends_the_retries(self):
        self.script(1, rate_limit_error(), card_error("insufficient_funds"))
        result = self.run_job(user(1))
        self.assertEqual(self.repo.marks, [("failed", 1, "insufficient_funds")])
        self.assertEqual(self.events, [attempt(1), slept(1), attempt(1)])
        self.assertEqual(result, summary(failed=1))


class Retries(BillingTest):
    """Rule 6."""

    def test_success_on_the_second_attempt_after_sleeping_one_second(self):
        for error in (connection_error, rate_limit_error):
            with self.subTest(error=error.__name__):
                self.events.clear()
                self.script(1, error(), "succeeded")
                result = self.run_job(user(1))
                self.assertEqual(self.events, [attempt(1), slept(1), attempt(1)])
                self.assertEqual(self.repo.marks, [("charged", 1, "pi_cus_1")])
                self.assertEqual(result, summary(charged=1))

    def test_success_on_the_third_attempt_after_sleeping_one_then_two_seconds(self):
        self.script(1, connection_error(), rate_limit_error(), "succeeded")
        result = self.run_job(user(1))
        self.assertEqual(self.events, [attempt(1), slept(1), attempt(1), slept(2), attempt(1)])
        self.assertEqual(self.repo.marks, [("charged", 1, "pi_cus_1")])
        self.assertEqual(result, summary(charged=1))

    def test_status_returned_on_a_retry_is_handled_as_usual(self):
        self.script(1, connection_error(), "requires_action")
        result = self.run_job(user(1))
        self.assertEqual(self.repo.marks, [("failed", 1, "requires_action")])
        self.assertEqual(result, summary(failed=1))

    def test_three_failures_leave_the_user_unmarked_and_deferred(self):
        for errors in ([connection_error] * 3,
                       [rate_limit_error] * 3,
                       [rate_limit_error, connection_error, rate_limit_error]):
            with self.subTest(errors=[error.__name__ for error in errors]):
                self.events.clear()
                self.script(1, *(error() for error in errors))
                result = self.run_job(user(1), user(2))
                # No sleep after the third failure; the next user is charged straight away.
                self.assertEqual(self.events, [attempt(1), slept(1), attempt(1), slept(2), attempt(1),
                                               attempt(2)])
                self.assertEqual(self.repo.marks, [("charged", 2, "pi_cus_2")])
                self.assertEqual(result, summary(charged=1, deferred=1))


class OtherErrors(BillingTest):
    """Rule 7."""

    def test_other_exception_stops_the_run_and_earlier_users_stay_marked(self):
        for error in (stripe.error.InvalidRequestError("No such customer: 'cus_3'", "customer"),
                      stripe.error.StripeError("Unexpected error"),
                      KeyError("price_cents")):
            with self.subTest(error=type(error).__name__):
                self.requests.clear()
                self.script(1, card_error("expired_card"))
                self.script(3, error)
                with self.assertRaises(type(error)) as raised:
                    self.run_job(user(1), user(2), user(3), user(4))
                self.assertIs(raised.exception, error)
                self.assertEqual(self.repo.marks, [("failed", 1, "expired_card"), ("charged", 2, "pi_cus_2")])
                self.assertEqual(self.keys(), ["trial-charge-1", "trial-charge-2", "trial-charge-3"])

    def test_other_exception_on_a_retry_stops_the_run(self):
        error = stripe.error.InvalidRequestError("No such payment_method: 'pm_1'", "payment_method")
        self.script(1, connection_error(), error)
        with self.assertRaises(stripe.error.InvalidRequestError):
            self.run_job(user(1), user(2))
        self.assertEqual(self.events, [attempt(1), slept(1), attempt(1)])
        self.assertEqual(self.repo.marks, [])


class Summary(BillingTest):
    """Rule 8."""

    def test_counts_each_outcome(self):
        self.script(2, "requires_action")
        self.script(3, card_error("card_declined"))
        self.script(4, connection_error(), rate_limit_error(), connection_error())
        result = self.run_job(user(1), user(2), user(3), user(4), user(5, ends=LATER), user(6, ends=LATER))
        self.assertEqual(result, {"charged": 1, "failed": 2, "deferred": 1, "not_due": 2})


class Invariants(BillingTest):
    """Seeded random nights: what must hold whatever Stripe answers."""

    OUTCOMES = (
        lambda: "succeeded",
        lambda: "requires_action",
        lambda: card_error("card_declined"),
        connection_error,
        rate_limit_error,
    )
    # Retryable errors are weighted up: a user is deferred only when all three attempts draw
    # one, which at equal weights is about 6% of due users, too few to test deferral well.
    WEIGHTS = (1, 1, 1, 2, 2)
    RETRYABLE = (stripe.error.APIConnectionError, stripe.error.RateLimitError)

    def test_every_user_is_counted_once_and_marked_at_most_once(self):
        rng = random.Random(20261206)
        totals = Counter()
        for night in range(300):
            self.requests.clear()
            users, all_retryable = [], set()
            for user_id in range(rng.randint(0, 6)):
                users.append(user(user_id, ends=NOW + timedelta(hours=rng.choice((-48, -1, 0, 1, 48)))))
                outcomes = [make() for make in rng.choices(self.OUTCOMES, self.WEIGHTS, k=3)]
                self.script(user_id, *outcomes)
                if all(isinstance(outcome, self.RETRYABLE) for outcome in outcomes):
                    all_retryable.add(user_id)

            with self.subTest(night=night):
                result = self.run_job(*users)
                due = [u["id"] for u in users if u["trial_ends_at"] <= NOW]
                marked = [mark[1] for mark in self.repo.marks]
                kinds = [mark[0] for mark in self.repo.marks]
                attempts = Counter(params["customer"] for params in self.requests)

                self.assertEqual(sum(result.values()), len(users))
                self.assertEqual(result["not_due"], len(users) - len(due))
                self.assertEqual(marked, [i for i in due if i in marked])  # each at most once, in order
                self.assertEqual(result["charged"], kinds.count("charged"))
                self.assertEqual(result["failed"], kinds.count("failed"))
                self.assertEqual(set(due) - set(marked), set(due) & all_retryable)  # who is deferred
                self.assertEqual(result["deferred"], len(set(due) - set(marked)))
                self.assertEqual(set(attempts), {f"cus_{i}" for i in due})
                self.assertLessEqual(max(attempts.values(), default=0), 3)
                for params in self.requests:
                    self.assertEqual(params["idempotency_key"],
                                     "trial-charge-" + params["customer"].removeprefix("cus_"))
            totals.update(result)

        # Unless the generated nights reached every outcome many times, the checks above prove little.
        self.assertTrue(all(totals[outcome] >= 50 for outcome in summary()), totals)


if __name__ == "__main__":
    unittest.main()
