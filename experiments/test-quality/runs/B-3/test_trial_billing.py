"""Unit tests for trial_billing.charge_expired_trials.

The job's docstring makes its module-level names stripe, time and datetime replaceable, so each test
swaps in a scripted PaymentIntent.create, a fixed clock and a sleep that only records its calls, and
hands the job an in-memory repo. The stand-in's real error classes are kept, so the job's except
clauses run as written. Nothing touches the network and nothing really sleeps.
"""
import collections
import random
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import stripe
import trial_billing

NOW = datetime(2026, 12, 6, 2, 0, tzinfo=timezone.utc)
PAST = NOW - timedelta(days=1)
LATER = NOW + timedelta(days=1)
NO_ONE_DUE = {"charged": 0, "failed": 0, "deferred": 0, "not_due": 0}


def make_user(user_id, trial_ends_at=PAST, price_cents=1500):
    return {
        "id": user_id,
        "customer_id": f"cus_{user_id}",
        "payment_method_id": f"pm_{user_id}",
        "trial_ends_at": trial_ends_at,
        "price_cents": price_cents,
    }


def intent(status="succeeded", intent_id="pi_1"):
    """What PaymentIntent.create returns: an object with .id and .status."""
    return SimpleNamespace(id=intent_id, status=status)


def card_error(code="card_declined"):
    return stripe.error.CardError("Your card was declined.", None, code)


def connection_error():
    return stripe.error.APIConnectionError("Could not connect to Stripe.")


def rate_limit_error():
    return stripe.error.RateLimitError("Too many requests.")


class FakeRepo:
    """In-memory repo: hands out its users and records every mark, in order."""

    def __init__(self, users):
        self.users = list(users)
        self.marks = []

    def users_on_trial(self):
        return list(self.users)

    def mark_charged(self, user_id, payment_intent_id):
        self.marks.append(("charged", user_id, payment_intent_id))

    def mark_failed(self, user_id, reason):
        self.marks.append(("failed", user_id, reason))


class BillingTest(unittest.TestCase):
    def setUp(self):
        self.create = mock.Mock(name="PaymentIntent.create")
        self.stripe_responds()  # any call the test did not script fails it
        self.clock = mock.Mock(name="datetime")
        self.clock.now.return_value = NOW
        self.time = mock.Mock(name="time")
        fake_stripe = SimpleNamespace(error=stripe.error, PaymentIntent=SimpleNamespace(create=self.create))
        for name, value in [("stripe", fake_stripe), ("datetime", self.clock), ("time", self.time)]:
            patcher = mock.patch.object(trial_billing, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def stripe_responds(self, *outcomes):
        """Each create call returns the next outcome, or raises it if it is an exception."""
        self.create.side_effect = [*outcomes, AssertionError("more PaymentIntent.create calls than scripted")]

    def run_job(self, *users):
        repo = FakeRepo(users)
        return trial_billing.charge_expired_trials(repo), repo

    def keys_sent(self):
        return [c.kwargs["idempotency_key"] for c in self.create.call_args_list]

    def assertSlept(self, *seconds):
        self.assertEqual(self.time.sleep.call_args_list, [mock.call(s) for s in seconds])


class DueDateTest(BillingTest):
    def test_trial_ending_exactly_now_is_due(self):
        self.stripe_responds(intent())
        summary, repo = self.run_job(make_user(1, trial_ends_at=NOW))
        self.assertEqual(repo.marks, [("charged", 1, "pi_1")])
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1})

    def test_trial_ending_after_now_is_counted_and_left_alone(self):
        summary, repo = self.run_job(make_user(1, trial_ends_at=NOW + timedelta(microseconds=1)))
        self.create.assert_not_called()
        self.assertEqual(repo.marks, [])
        self.assertEqual(summary, {**NO_ONE_DUE, "not_due": 1})

    def test_clock_is_read_once_in_utc(self):
        # A second reading would make user 2 due; the job must judge everyone by the first.
        self.clock.now.side_effect = [NOW, NOW + timedelta(days=2)]
        self.stripe_responds(intent())
        summary, _ = self.run_job(make_user(1), make_user(2, trial_ends_at=LATER))
        self.clock.now.assert_called_once_with(timezone.utc)
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1, "not_due": 1})


class ChargeTest(BillingTest):
    def test_due_user_is_charged_off_session_with_a_key_for_that_user(self):
        self.stripe_responds(intent(intent_id="pi_42"))
        summary, repo = self.run_job(make_user(42, price_cents=1999))
        self.create.assert_called_once_with(
            amount=1999,
            currency="usd",
            customer="cus_42",
            payment_method="pm_42",
            off_session=True,
            confirm=True,
            idempotency_key="trial-charge-42",
        )
        self.assertEqual(repo.marks, [("charged", 42, "pi_42")])
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1})

    def test_due_users_are_charged_in_the_order_given(self):
        self.stripe_responds(intent(intent_id="pi_a"), intent(intent_id="pi_b"), intent(intent_id="pi_c"))
        _, repo = self.run_job(make_user(3), make_user(1), make_user(2))
        self.assertEqual(self.keys_sent(), ["trial-charge-3", "trial-charge-1", "trial-charge-2"])
        self.assertEqual(repo.marks, [("charged", 3, "pi_a"), ("charged", 1, "pi_b"), ("charged", 2, "pi_c")])

    def test_next_nights_run_sends_the_same_key(self):
        self.stripe_responds(connection_error(), connection_error(), connection_error(), intent())
        first_night, _ = self.run_job(make_user(42))
        second_night, _ = self.run_job(make_user(42))
        self.assertEqual(self.keys_sent(), ["trial-charge-42"] * 4)
        self.assertEqual(first_night, {**NO_ONE_DUE, "deferred": 1})
        self.assertEqual(second_night, {**NO_ONE_DUE, "charged": 1})

    def test_status_other_than_succeeded_marks_failed_with_the_status(self):
        self.stripe_responds(intent(status="requires_action"))
        summary, repo = self.run_job(make_user(1))
        self.assertEqual(self.create.call_count, 1)
        self.assertEqual(repo.marks, [("failed", 1, "requires_action")])
        self.assertEqual(summary, {**NO_ONE_DUE, "failed": 1})

    def test_card_error_marks_failed_with_its_code_and_moves_on(self):
        self.stripe_responds(card_error("insufficient_funds"), intent(intent_id="pi_2"))
        summary, repo = self.run_job(make_user(1), make_user(2))
        self.assertEqual(self.keys_sent(), ["trial-charge-1", "trial-charge-2"])  # a decline is not retried
        self.assertSlept()
        self.assertEqual(repo.marks, [("failed", 1, "insufficient_funds"), ("charged", 2, "pi_2")])
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1, "failed": 1})


class RetryTest(BillingTest):
    def test_connection_error_is_retried_with_the_same_request_after_1_second(self):
        self.stripe_responds(connection_error(), intent())
        summary, repo = self.run_job(make_user(1))
        first, second = self.create.call_args_list
        self.assertEqual(first, second)
        self.assertSlept(1)
        self.assertEqual(repo.marks, [("charged", 1, "pi_1")])
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1})

    def test_rate_limit_errors_wait_1_then_2_seconds(self):
        self.stripe_responds(rate_limit_error(), rate_limit_error(), intent())
        summary, repo = self.run_job(make_user(1))
        self.assertEqual(self.keys_sent(), ["trial-charge-1"] * 3)
        self.assertSlept(1, 2)
        self.assertEqual(repo.marks, [("charged", 1, "pi_1")])
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1})

    def test_three_transient_failures_defer_the_user_and_move_on(self):
        self.stripe_responds(connection_error(), rate_limit_error(), connection_error(), intent(intent_id="pi_2"))
        summary, repo = self.run_job(make_user(1), make_user(2))
        self.assertEqual(self.keys_sent(), ["trial-charge-1"] * 3 + ["trial-charge-2"])
        self.assertSlept(1, 2)  # no sleep after the third attempt
        self.assertEqual(repo.marks, [("charged", 2, "pi_2")])  # user 1 is left unmarked for tomorrow
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1, "deferred": 1})

    def test_card_error_on_a_retry_marks_failed_and_ends_the_retries(self):
        self.stripe_responds(connection_error(), card_error("expired_card"), intent(intent_id="pi_2"))
        summary, repo = self.run_job(make_user(1), make_user(2))
        self.assertEqual(self.keys_sent(), ["trial-charge-1", "trial-charge-1", "trial-charge-2"])
        self.assertSlept(1)
        self.assertEqual(repo.marks, [("failed", 1, "expired_card"), ("charged", 2, "pi_2")])
        self.assertEqual(summary, {**NO_ONE_DUE, "charged": 1, "failed": 1})


class StopTest(BillingTest):
    def test_other_errors_stop_the_run_unretried_and_keep_earlier_marks(self):
        for error in (
            stripe.error.InvalidRequestError("No such customer: 'cus_2'", "customer"),
            stripe.error.StripeError("Invalid API Key provided"),
            RuntimeError("unexpected"),
        ):
            with self.subTest(error=type(error).__name__):
                self.create.reset_mock()
                self.time.reset_mock()
                self.stripe_responds(intent(), error)
                repo = FakeRepo([make_user(1), make_user(2), make_user(3)])
                with self.assertRaises(type(error)) as raised:
                    trial_billing.charge_expired_trials(repo)
                self.assertIs(raised.exception, error)
                self.assertEqual(self.keys_sent(), ["trial-charge-1", "trial-charge-2"])  # user 3 is never tried
                self.assertSlept()
                self.assertEqual(repo.marks, [("charged", 1, "pi_1")])

    def test_other_error_during_retries_stops_the_run(self):
        error = stripe.error.InvalidRequestError("No such PaymentMethod: 'pm_1'", "payment_method")
        self.stripe_responds(rate_limit_error(), error)
        repo = FakeRepo([make_user(1), make_user(2)])
        with self.assertRaises(stripe.error.InvalidRequestError) as raised:
            trial_billing.charge_expired_trials(repo)
        self.assertIs(raised.exception, error)
        self.assertEqual(self.keys_sent(), ["trial-charge-1", "trial-charge-1"])
        self.assertEqual(repo.marks, [])


class SummaryTest(BillingTest):
    def test_no_users(self):
        summary, _ = self.run_job()
        self.assertEqual(summary, NO_ONE_DUE)
        self.create.assert_not_called()

    def test_every_outcome_is_counted(self):
        self.stripe_responds(
            intent(intent_id="pi_1"),  # user 1: charged
            intent(status="requires_action"),  # user 2: failed on its status
            card_error("card_declined"),  # user 3: failed on a decline
            connection_error(), connection_error(), connection_error(),  # user 4: deferred
        )
        users = [make_user(1), make_user(2), make_user(3), make_user(4), make_user(5, trial_ends_at=LATER)]
        summary, repo = self.run_job(*users)
        self.assertEqual(summary, {"charged": 1, "failed": 2, "deferred": 1, "not_due": 1})
        self.assertEqual(
            repo.marks,
            [("charged", 1, "pi_1"), ("failed", 2, "requires_action"), ("failed", 3, "card_declined")],
        )


TRIAL_ENDS = [
    NOW - timedelta(days=30),
    NOW - timedelta(microseconds=1),
    NOW,
    NOW + timedelta(microseconds=1),
    NOW + timedelta(days=30),
]


def random_night(rng):
    """Random users and Stripe outcomes for one night, with what the docstring's rules say must happen."""
    users, outcomes = [], []
    expected = {"summary": dict(NO_ONE_DUE), "marks": [], "calls": [], "sleeps": []}
    for user_id in range(rng.randint(0, 6)):
        user = make_user(user_id, rng.choice(TRIAL_ENDS), rng.choice([500, 1500, 9900]))
        users.append(user)
        if user["trial_ends_at"] > NOW:
            expected["summary"]["not_due"] += 1
            continue
        call = mock.call(
            amount=user["price_cents"],
            currency="usd",
            customer=user["customer_id"],
            payment_method=user["payment_method_id"],
            off_session=True,
            confirm=True,
            idempotency_key=f"trial-charge-{user_id}",
        )
        transient = rng.choice([0, 0, 1, 2, 3])
        outcomes += [rng.choice([connection_error, rate_limit_error])() for _ in range(transient)]
        expected["calls"] += [call] * transient
        expected["sleeps"] += [mock.call(s) for s in (1, 2)[:transient]]
        if transient == 3:
            expected["summary"]["deferred"] += 1
            continue
        expected["calls"].append(call)
        final = rng.choice(["succeeded", "requires_action", "processing", "card_error"])
        if final == "card_error":
            outcomes.append(card_error("do_not_honor"))
            expected["marks"].append(("failed", user_id, "do_not_honor"))
            expected["summary"]["failed"] += 1
        elif final == "succeeded":
            outcomes.append(intent(intent_id=f"pi_{user_id}"))
            expected["marks"].append(("charged", user_id, f"pi_{user_id}"))
            expected["summary"]["charged"] += 1
        else:
            outcomes.append(intent(status=final))
            expected["marks"].append(("failed", user_id, final))
            expected["summary"]["failed"] += 1
    return users, outcomes, expected


class RandomNightTest(BillingTest):
    def test_random_nights_follow_the_rules(self):
        seen = collections.Counter()
        for seed in range(300):
            with self.subTest(seed=seed):
                users, outcomes, expected = random_night(random.Random(seed))
                self.create.reset_mock()
                self.time.reset_mock()
                self.stripe_responds(*outcomes)
                summary, repo = self.run_job(*users)
                self.assertEqual(summary, expected["summary"])
                self.assertEqual(repo.marks, expected["marks"])
                self.assertEqual(self.create.call_args_list, expected["calls"])
                self.assertEqual(self.time.sleep.call_args_list, expected["sleeps"])
                seen.update(outcome for outcome, n in summary.items() if n)
                seen["several due"] += sum(summary.values()) - summary["not_due"] >= 2
        # Make sure the generated nights are not mostly trivial ones.
        for kind in ("charged", "failed", "deferred", "not_due", "several due"):
            self.assertGreaterEqual(seen[kind], 75, f"too few random nights with {kind}: {dict(seen)}")


if __name__ == "__main__":
    unittest.main()
