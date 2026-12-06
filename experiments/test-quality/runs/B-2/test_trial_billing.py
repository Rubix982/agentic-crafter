"""Unit tests for trial_billing.charge_expired_trials, grouped by the rules in its docstring.

The docstring makes the module-level names stripe, time and datetime part of the job's interface,
so the tests replace them: stripe with a fake PaymentIntent.create that keeps stripe's real error
classes, time with a sleep that only records, and datetime with a fixed clock. No test uses the
network or really sleeps.
"""
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import stripe
import trial_billing

NOW = datetime(2026, 12, 6, 3, 0, tzinfo=timezone.utc)
YESTERDAY = NOW - timedelta(days=1)


def make_user(user_id, trial_ends_at=YESTERDAY, price_cents=1500):
    return {
        "id": user_id,
        "customer_id": f"cus_{user_id}",
        "payment_method_id": f"pm_{user_id}",
        "trial_ends_at": trial_ends_at,
        "price_cents": price_cents,
    }


def intent(intent_id, status="succeeded"):
    """A PaymentIntent as the job sees it: only .id and .status are read."""
    return SimpleNamespace(id=intent_id, status=status)


# Errors are stripe's own classes built with their real constructors, so the job gets exactly what
# the library raises. The CardError message differs from its code, so a test fails if the job
# records the message instead of the code.
def card_error(code):
    return stripe.error.CardError("Your card was declined.", "payment_method", code)


def connection_error():
    return stripe.error.APIConnectionError("Could not connect to Stripe.")


def rate_limit_error():
    return stripe.error.RateLimitError("Too many requests.", http_status=429)


class FakeRepo:
    def __init__(self, users):
        self.users = list(users)
        self.marks = []  # in call order: ("charged", user_id, intent_id) or ("failed", user_id, reason)

    def users_on_trial(self):
        return list(self.users)

    def mark_charged(self, user_id, payment_intent_id):
        self.marks.append(("charged", user_id, payment_intent_id))

    def mark_failed(self, user_id, reason):
        self.marks.append(("failed", user_id, reason))


class FakeClock:
    """Stands in for the datetime class. now(tz) is aware in tz and naive without one, like
    datetime.now. Each reading moves the clock on by `tick`, as if time passed during the run."""

    def __init__(self, start, tick=timedelta(0)):
        self.current = start
        self.tick = tick
        self.reads = 0

    def now(self, tz=None):
        reading = self.current
        self.current += self.tick
        self.reads += 1
        return reading.astimezone(tz) if tz is not None else reading.replace(tzinfo=None)


class ChargeExpiredTrialsTest(unittest.TestCase):
    def setUp(self):
        self.outcomes = []  # what each charge attempt returns or raises, in order
        self.charges = []   # keyword arguments of each PaymentIntent.create call
        self.events = []    # ("charge", idempotency_key) and ("sleep", seconds), in the order they happen
        self.clock = FakeClock(NOW)
        self.replace("stripe", SimpleNamespace(
            PaymentIntent=SimpleNamespace(create=self.fake_create), error=stripe.error))
        self.replace("time", SimpleNamespace(sleep=lambda seconds: self.events.append(("sleep", seconds))))
        self.replace("datetime", self.clock)

    def replace(self, name, fake):
        patcher = mock.patch.object(trial_billing, name, fake)
        patcher.start()
        self.addCleanup(patcher.stop)

    def fake_create(self, **params):
        self.charges.append(params)
        self.events.append(("charge", params.get("idempotency_key")))
        if not self.outcomes:
            raise AssertionError(f"unexpected charge attempt: {params}")
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    def run_job(self, *users):
        self.repo = FakeRepo(users)
        return trial_billing.charge_expired_trials(self.repo)

    @staticmethod
    def summary(charged=0, failed=0, deferred=0, not_due=0):
        return {"charged": charged, "failed": failed, "deferred": deferred, "not_due": not_due}

    def charge_keys(self):
        return [key for kind, key in self.events if kind == "charge"]

    def sleeps(self):
        return [seconds for kind, seconds in self.events if kind == "sleep"]

    # Rules 1 and 3: what a due user is charged.

    def test_due_user_is_charged_their_price_in_usd_off_session_with_their_key(self):
        self.outcomes = [intent("pi_123")]

        result = self.run_job(make_user("u1", price_cents=1999))

        self.assertEqual(result, self.summary(charged=1))
        self.assertEqual(self.repo.marks, [("charged", "u1", "pi_123")])
        self.assertEqual(len(self.charges), 1)
        # Only the arguments the rules need are checked, so passing extra ones (metadata, say) is allowed.
        expected = {
            "amount": 1999,
            "currency": "usd",
            "customer": "cus_u1",
            "payment_method": "pm_u1",
            "off_session": True,
            "confirm": True,
            "idempotency_key": "trial-charge-u1",
        }
        self.assertEqual({name: self.charges[0].get(name) for name in expected}, expected)

    # Rule 2: who is due.

    def test_trial_ending_exactly_now_is_due_and_a_microsecond_later_is_not(self):
        self.outcomes = [intent("pi_1")]

        result = self.run_job(make_user("u1", trial_ends_at=NOW),
                              make_user("u2", trial_ends_at=NOW + timedelta(microseconds=1)))

        self.assertEqual(result, self.summary(charged=1, not_due=1))
        self.assertEqual(self.repo.marks, [("charged", "u1", "pi_1")])
        self.assertEqual(self.charge_keys(), ["trial-charge-u1"])

    def test_clock_is_read_once_so_a_trial_ending_during_the_run_waits_for_tomorrow(self):
        # Each reading of this clock is a minute after the last. u2's trial ends 30 seconds after
        # the run starts, so u2 becomes due only if the job reads the clock again after u1.
        self.clock.tick = timedelta(minutes=1)
        self.outcomes = [intent("pi_1"), intent("pi_2")]

        result = self.run_job(make_user("u1"), make_user("u2", trial_ends_at=NOW + timedelta(seconds=30)))

        self.assertEqual(result, self.summary(charged=1, not_due=1))
        self.assertEqual(self.repo.marks, [("charged", "u1", "pi_1")])
        self.assertEqual(self.clock.reads, 1)

    # Rule 4: the PaymentIntent's status.

    def test_any_status_but_succeeded_marks_the_user_failed_with_that_status(self):
        for status in ("requires_action", "requires_payment_method", "processing", "canceled"):
            with self.subTest(status=status):
                self.outcomes = [intent("pi_1", status=status)]

                result = self.run_job(make_user("u1"))

                self.assertEqual(result, self.summary(failed=1))
                self.assertEqual(self.repo.marks, [("failed", "u1", status)])

    # Rule 5: card errors.

    def test_card_error_marks_user_failed_with_its_code_without_retrying_and_moves_on(self):
        self.outcomes = [card_error("insufficient_funds"), intent("pi_2")]

        result = self.run_job(make_user("u1"), make_user("u2"))

        self.assertEqual(result, self.summary(charged=1, failed=1))
        self.assertEqual(self.repo.marks, [("failed", "u1", "insufficient_funds"), ("charged", "u2", "pi_2")])
        self.assertEqual(self.charge_keys(), ["trial-charge-u1", "trial-charge-u2"])
        self.assertEqual(self.sleeps(), [])

    # Rule 6: connection and rate-limit errors.

    def test_transient_error_is_retried_with_the_same_key_after_one_second(self):
        for error in (connection_error(), rate_limit_error()):
            with self.subTest(error=type(error).__name__):
                self.events.clear()
                self.outcomes = [error, intent("pi_1")]

                result = self.run_job(make_user("u1"))

                self.assertEqual(result, self.summary(charged=1))
                self.assertEqual(self.repo.marks, [("charged", "u1", "pi_1")])
                self.assertEqual(self.events, [
                    ("charge", "trial-charge-u1"), ("sleep", 1),
                    ("charge", "trial-charge-u1"),
                ])

    def test_second_failure_waits_two_seconds_and_the_third_attempt_can_succeed(self):
        self.outcomes = [rate_limit_error(), connection_error(), intent("pi_1")]

        result = self.run_job(make_user("u1"))

        self.assertEqual(result, self.summary(charged=1))
        self.assertEqual(self.repo.marks, [("charged", "u1", "pi_1")])
        self.assertEqual(self.events, [
            ("charge", "trial-charge-u1"), ("sleep", 1),
            ("charge", "trial-charge-u1"), ("sleep", 2),
            ("charge", "trial-charge-u1"),
        ])

    def test_three_transient_failures_defer_the_user_unmarked_and_the_next_user_starts_afresh(self):
        self.outcomes = [
            connection_error(), rate_limit_error(), connection_error(),  # u1: every attempt fails
            rate_limit_error(), intent("pi_2"),                          # u2
        ]

        result = self.run_job(make_user("u1"), make_user("u2"))

        self.assertEqual(result, self.summary(charged=1, deferred=1))
        self.assertEqual(self.repo.marks, [("charged", "u2", "pi_2")])  # u1 is left for the next night
        self.assertEqual(self.events, [
            ("charge", "trial-charge-u1"), ("sleep", 1),
            ("charge", "trial-charge-u1"), ("sleep", 2),
            ("charge", "trial-charge-u1"),  # no fourth attempt, no sleep after the last failure
            ("charge", "trial-charge-u2"), ("sleep", 1),
            ("charge", "trial-charge-u2"),
        ])

    def test_card_error_on_a_retry_marks_the_user_failed(self):
        self.outcomes = [connection_error(), card_error("expired_card")]

        result = self.run_job(make_user("u1"))

        self.assertEqual(result, self.summary(failed=1))
        self.assertEqual(self.repo.marks, [("failed", "u1", "expired_card")])
        self.assertEqual(self.events, [
            ("charge", "trial-charge-u1"), ("sleep", 1),
            ("charge", "trial-charge-u1"),
        ])

    def test_next_night_charges_a_deferred_user_with_the_same_key(self):
        self.outcomes = [connection_error(), connection_error(), connection_error()]
        first_night = self.run_job(make_user("u1"))
        self.clock.current = NOW + timedelta(days=1)
        self.outcomes = [intent("pi_1")]
        second_night = self.run_job(make_user("u1"))

        self.assertEqual(first_night, self.summary(deferred=1))
        self.assertEqual(second_night, self.summary(charged=1))
        self.assertEqual(self.repo.marks, [("charged", "u1", "pi_1")])
        self.assertEqual(self.charge_keys(), ["trial-charge-u1"] * 4)

    # Rule 7: any other exception.

    def test_any_other_error_stops_the_run_and_earlier_users_stay_marked(self):
        for error in (stripe.error.InvalidRequestError("No such customer: 'cus_u2'", "customer"),
                      TimeoutError("timed out")):
            with self.subTest(error=type(error).__name__):
                self.events.clear()
                self.outcomes = [intent("pi_1"), error, intent("pi_3")]

                with self.assertRaises(type(error)) as raised:
                    self.run_job(make_user("u1"), make_user("u2"), make_user("u3"))

                self.assertIs(raised.exception, error)
                self.assertEqual(self.repo.marks, [("charged", "u1", "pi_1")])
                # u2 is tried once, not retried; u3 is never tried.
                self.assertEqual(self.charge_keys(), ["trial-charge-u1", "trial-charge-u2"])
                self.assertEqual(self.sleeps(), [])

    # Rule 8: the summary, and handling users in order.

    def test_no_users_gives_every_count_as_zero(self):
        self.assertEqual(self.run_job(), self.summary())
        self.assertEqual(self.charges, [])

    def test_mixed_night_handles_users_in_order_and_counts_each_outcome(self):
        self.outcomes = [
            intent("pi_a"),                                              # a
            intent("pi_c", status="requires_action"),                    # c
            card_error("card_declined"),                                 # d
            connection_error(), connection_error(), rate_limit_error(),  # e
            intent("pi_f"),                                              # f
        ]

        result = self.run_job(make_user("a"), make_user("b", trial_ends_at=NOW + timedelta(days=3)),
                              make_user("c"), make_user("d"), make_user("e"), make_user("f"))

        self.assertEqual(result, self.summary(charged=2, failed=2, deferred=1, not_due=1))
        self.assertEqual(self.repo.marks, [
            ("charged", "a", "pi_a"),
            ("failed", "c", "requires_action"),
            ("failed", "d", "card_declined"),
            ("charged", "f", "pi_f"),
        ])
        self.assertEqual(self.charge_keys(), [
            "trial-charge-a", "trial-charge-c", "trial-charge-d",
            "trial-charge-e", "trial-charge-e", "trial-charge-e",
            "trial-charge-f",
        ])


if __name__ == "__main__":
    unittest.main()
