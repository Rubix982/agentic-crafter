"""Unit tests for trial_billing.charge_expired_trials.

Every test replaces stripe.PaymentIntent.create (no network), the module's `time` (nothing really sleeps)
and its `datetime` (a fixed "now"), and passes in a mock repo. Each PaymentIntent.create call and each
sleep is logged, in order, in self.events, so tests can check the exact sequence of attempts and back-offs.
"""
import itertools
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import stripe
import trial_billing

NOW = datetime(2026, 12, 6, 2, 0, tzinfo=timezone.utc)
PAST = NOW - timedelta(days=1)
FUTURE = NOW + timedelta(days=1)


def make_user(user_id, trial_ends_at=PAST, price_cents=1500):
    return {
        "id": user_id,
        "customer_id": f"cus_{user_id}",
        "payment_method_id": f"pm_{user_id}",
        "trial_ends_at": trial_ends_at,
        "price_cents": price_cents,
    }


def intent(status="succeeded", intent_id="pi_123"):
    return SimpleNamespace(id=intent_id, status=status)


def card_error(code):
    return stripe.error.CardError("Your card was declined.", None, code)


def connection_error():
    return stripe.error.APIConnectionError("Network error communicating with Stripe")


def rate_limit_error():
    return stripe.error.RateLimitError("Too many requests", http_status=429)


def summary(charged=0, failed=0, deferred=0, not_due=0):
    return {"charged": charged, "failed": failed, "deferred": deferred, "not_due": not_due}


class ChargeExpiredTrialsTest(unittest.TestCase):
    def setUp(self):
        self.events = []    # ("create", idempotency_key) and ("sleep", seconds), in call order
        self.outcomes = []  # what successive PaymentIntent.create calls return (or raise, if an exception)
        self.create = self._patch(trial_billing.stripe.PaymentIntent, "create", side_effect=self._fake_create)
        self.time = self._patch(trial_billing, "time", spec=["sleep"])
        self.time.sleep.side_effect = lambda seconds: self.events.append(("sleep", seconds))
        self.datetime = self._patch(trial_billing, "datetime", spec=["now"])
        self.datetime.now.return_value = NOW

    def _patch(self, target, attribute, **kwargs):
        patcher = mock.patch.object(target, attribute, **kwargs)
        self.addCleanup(patcher.stop)
        return patcher.start()

    def _fake_create(self, **params):
        self.events.append(("create", params.get("idempotency_key")))
        if not self.outcomes:
            raise AssertionError(f"unexpected PaymentIntent.create call: {params}")
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome

    def script(self, *outcomes):
        """Queue the results of the next PaymentIntent.create calls."""
        self.outcomes.extend(outcomes)

    def reset(self):
        self.events.clear()
        self.outcomes.clear()
        self.create.reset_mock()
        self.time.reset_mock()

    def run_job(self, *users):
        self.repo = mock.Mock(spec_set=["users_on_trial", "mark_charged", "mark_failed"])
        self.repo.users_on_trial.return_value = list(users)
        return trial_billing.charge_expired_trials(self.repo)

    def marks(self):
        """The repo's mark_charged / mark_failed calls, in order."""
        return [c for c in self.repo.method_calls if c[0] != "users_on_trial"]

    # Rule 2: the time is taken once; a user is due when trial_ends_at <= now.

    def test_user_whose_trial_ends_exactly_now_is_due(self):
        self.script(intent("succeeded", "pi_7"))
        result = self.run_job(make_user(7, trial_ends_at=NOW))
        self.assertEqual(self.events, [("create", "trial-charge-7")])
        self.assertEqual(self.marks(), [mock.call.mark_charged(7, "pi_7")])
        self.assertEqual(result, summary(charged=1))

    def test_user_whose_trial_ends_after_now_is_not_due_and_left_alone(self):
        result = self.run_job(make_user(7, trial_ends_at=NOW + timedelta(microseconds=1)))
        self.assertEqual(self.events, [])
        self.assertEqual(self.marks(), [])
        self.assertEqual(result, summary(not_due=1))

    def test_only_due_users_are_charged(self):
        self.script(intent("succeeded", "pi_1"), intent("succeeded", "pi_3"))
        result = self.run_job(
            make_user(1, trial_ends_at=PAST),
            make_user(2, trial_ends_at=FUTURE),
            make_user(3, trial_ends_at=NOW - timedelta(microseconds=1)),
            make_user(4, trial_ends_at=FUTURE),
        )
        self.assertEqual(self.events, [("create", "trial-charge-1"), ("create", "trial-charge-3")])
        self.assertEqual(self.marks(), [mock.call.mark_charged(1, "pi_1"), mock.call.mark_charged(3, "pi_3")])
        self.assertEqual(result, summary(charged=2, not_due=2))

    def test_current_time_is_taken_once_in_utc_and_used_for_every_user(self):
        # Any later call to now() returns a later time, which would wrongly make user 2 due.
        clock = itertools.chain([NOW], itertools.repeat(NOW + timedelta(hours=1)))
        self.datetime.now.side_effect = lambda *args, **kwargs: next(clock)
        self.script(intent())
        result = self.run_job(make_user(1, trial_ends_at=PAST), make_user(2, trial_ends_at=NOW + timedelta(minutes=30)))
        self.datetime.now.assert_called_once_with(timezone.utc)
        self.assertEqual(result, summary(charged=1, not_due=1))

    # Rule 3: one PaymentIntent per due user, in order, with a stable idempotency key.

    def test_payment_intent_charges_the_users_price_in_usd_off_session_and_confirmed(self):
        self.script(intent())
        self.run_job(make_user(42, price_cents=2999))
        self.create.assert_called_once()
        args, kwargs = self.create.call_args
        self.assertEqual(args, ())
        expected = {
            "amount": 2999,
            "currency": "usd",
            "customer": "cus_42",
            "payment_method": "pm_42",
            "off_session": True,
            "confirm": True,
            "idempotency_key": "trial-charge-42",
        }
        self.assertEqual({name: kwargs.get(name) for name in expected}, expected)

    def test_due_users_are_charged_in_order_each_with_its_own_key(self):
        self.script(intent("succeeded", "pi_a"), intent("succeeded", "pi_b"), intent("succeeded", "pi_c"))
        self.run_job(make_user(3), make_user(1), make_user(2))
        self.assertEqual(
            self.events,
            [("create", "trial-charge-3"), ("create", "trial-charge-1"), ("create", "trial-charge-2")],
        )
        self.assertEqual(
            self.marks(),
            [mock.call.mark_charged(3, "pi_a"), mock.call.mark_charged(1, "pi_b"), mock.call.mark_charged(2, "pi_c")],
        )

    def test_next_nights_run_uses_the_same_idempotency_key(self):
        # Night 1: Stripe is unreachable on every attempt, so the user is deferred.
        self.script(connection_error(), connection_error(), connection_error())
        first_night = self.run_job(make_user(7))
        self.assertEqual(self.marks(), [])
        # Night 2: the charge goes through.
        self.datetime.now.return_value = NOW + timedelta(days=1)
        self.script(intent("succeeded", "pi_7"))
        second_night = self.run_job(make_user(7))

        keys = [c.kwargs["idempotency_key"] for c in self.create.call_args_list]
        self.assertEqual(keys, ["trial-charge-7"] * 4)
        self.assertEqual(first_night, summary(deferred=1))
        self.assertEqual(second_night, summary(charged=1))
        self.assertEqual(self.marks(), [mock.call.mark_charged(7, "pi_7")])

    # Rule 4: "succeeded" marks the user charged; any other status marks them failed.

    def test_succeeded_intent_marks_user_charged_with_the_intent_id(self):
        self.script(intent("succeeded", "pi_abc"))
        result = self.run_job(make_user(7))
        self.assertEqual(self.marks(), [mock.call.mark_charged(7, "pi_abc")])
        self.assertEqual(result, summary(charged=1))

    def test_any_other_status_marks_user_failed_with_the_status_as_reason(self):
        for status in ("requires_action", "requires_payment_method", "processing", "canceled"):
            with self.subTest(status=status):
                self.reset()
                self.script(intent(status, "pi_abc"))
                result = self.run_job(make_user(7))
                self.assertEqual(self.events, [("create", "trial-charge-7")])  # not retried
                self.assertEqual(self.marks(), [mock.call.mark_failed(7, status)])
                self.assertEqual(result, summary(failed=1))

    # Rule 5: a CardError marks the user failed with the error's code, and the run goes on.

    def test_card_error_marks_user_failed_with_the_error_code_and_moves_on(self):
        self.script(card_error("insufficient_funds"), intent("succeeded", "pi_2"))
        result = self.run_job(make_user(1), make_user(2))
        # Not retried, and no back-off.
        self.assertEqual(self.events, [("create", "trial-charge-1"), ("create", "trial-charge-2")])
        self.assertEqual(
            self.marks(),
            [mock.call.mark_failed(1, "insufficient_funds"), mock.call.mark_charged(2, "pi_2")],
        )
        self.assertEqual(result, summary(charged=1, failed=1))

    # Rule 6: connection and rate-limit errors are retried: 3 attempts at most, sleeping 1s then 2s.

    def test_connection_error_is_retried_after_one_second_with_the_same_key(self):
        self.script(connection_error(), intent("succeeded", "pi_7"))
        result = self.run_job(make_user(7))
        self.assertEqual(self.events, [("create", "trial-charge-7"), ("sleep", 1), ("create", "trial-charge-7")])
        self.assertEqual(self.marks(), [mock.call.mark_charged(7, "pi_7")])
        self.assertEqual(result, summary(charged=1))

    def test_rate_limit_errors_are_retried_after_one_then_two_seconds(self):
        self.script(rate_limit_error(), rate_limit_error(), intent("succeeded", "pi_7"))
        result = self.run_job(make_user(7))
        self.assertEqual(
            self.events,
            [
                ("create", "trial-charge-7"), ("sleep", 1),
                ("create", "trial-charge-7"), ("sleep", 2),
                ("create", "trial-charge-7"),
            ],
        )
        self.assertEqual(self.marks(), [mock.call.mark_charged(7, "pi_7")])
        self.assertEqual(result, summary(charged=1))

    def test_three_failed_attempts_leave_the_user_unmarked_and_the_run_goes_on(self):
        failure_sequences = {
            "connection errors": (connection_error, connection_error, connection_error),
            "rate limit errors": (rate_limit_error, rate_limit_error, rate_limit_error),
            "mixed": (rate_limit_error, connection_error, rate_limit_error),
        }
        for name, failures in failure_sequences.items():
            with self.subTest(name):
                self.reset()
                self.script(*(make_error() for make_error in failures), intent("succeeded", "pi_8"))
                result = self.run_job(make_user(7), make_user(8))
                # Exactly 3 attempts, no sleep after the last one, then straight on to the next user.
                self.assertEqual(
                    self.events,
                    [
                        ("create", "trial-charge-7"), ("sleep", 1),
                        ("create", "trial-charge-7"), ("sleep", 2),
                        ("create", "trial-charge-7"),
                        ("create", "trial-charge-8"),
                    ],
                )
                self.assertEqual(self.marks(), [mock.call.mark_charged(8, "pi_8")])
                self.assertEqual(result, summary(charged=1, deferred=1))

    def test_card_error_on_a_retry_marks_user_failed_without_further_attempts(self):
        self.script(rate_limit_error(), card_error("card_declined"))
        result = self.run_job(make_user(7))
        self.assertEqual(self.events, [("create", "trial-charge-7"), ("sleep", 1), ("create", "trial-charge-7")])
        self.assertEqual(self.marks(), [mock.call.mark_failed(7, "card_declined")])
        self.assertEqual(result, summary(failed=1))

    # Rule 7: any other exception stops the run; users already processed stay marked.

    def test_any_other_exception_stops_the_run_and_earlier_marks_stand(self):
        fatal_errors = [
            stripe.error.InvalidRequestError("No such customer: 'cus_2'", "customer"),
            stripe.error.StripeError("Something went wrong"),
            RuntimeError("unexpected"),
        ]
        for error in fatal_errors:
            with self.subTest(type(error).__name__):
                self.reset()
                self.script(intent("succeeded", "pi_1"), error)
                with self.assertRaises(type(error)) as raised:
                    self.run_job(make_user(1), make_user(2), make_user(3))
                self.assertIs(raised.exception, error)
                # User 2 was tried once (no retry, no sleep) and user 3 never.
                self.assertEqual(self.events, [("create", "trial-charge-1"), ("create", "trial-charge-2")])
                self.assertEqual(self.marks(), [mock.call.mark_charged(1, "pi_1")])

    # Rule 8: the summary counts every outcome.

    def test_summary_counts_each_kind_of_outcome(self):
        self.script(
            intent("succeeded", "pi_1"),                                  # user 1: charged
            intent("requires_action", "pi_2"),                            # user 2: failed
            card_error("expired_card"),                                   # user 3: failed
            connection_error(), rate_limit_error(), connection_error(),   # user 4: deferred
        )
        result = self.run_job(
            make_user(1),
            make_user(5, trial_ends_at=FUTURE),
            make_user(2),
            make_user(3),
            make_user(6, trial_ends_at=FUTURE),
            make_user(4),
        )
        self.assertEqual(result, {"charged": 1, "failed": 2, "deferred": 1, "not_due": 2})
        self.assertEqual(
            self.marks(),
            [
                mock.call.mark_charged(1, "pi_1"),
                mock.call.mark_failed(2, "requires_action"),
                mock.call.mark_failed(3, "expired_card"),
            ],
        )

    def test_no_users_on_trial_gives_an_all_zero_summary(self):
        result = self.run_job()
        self.repo.users_on_trial.assert_called_once_with()
        self.assertEqual(self.events, [])
        self.assertEqual(result, {"charged": 0, "failed": 0, "deferred": 0, "not_due": 0})


if __name__ == "__main__":
    unittest.main()
