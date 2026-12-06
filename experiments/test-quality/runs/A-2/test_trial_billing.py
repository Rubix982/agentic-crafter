"""Unit tests for trial_billing.charge_expired_trials.

Each test replaces the module-level names stripe, time and datetime in trial_billing. Its docstring
says these names are part of its interface. With them replaced, nothing touches the network, nothing
really sleeps, and "now" is a fixed instant.
"""
import itertools
import types
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock
from unittest.mock import call

import stripe
import trial_billing

NOW = datetime(2026, 12, 6, 3, 0, tzinfo=timezone.utc)
YESTERDAY = NOW - timedelta(days=1)
TOMORROW = NOW + timedelta(days=1)


def make_user(uid, trial_ends_at=YESTERDAY, price_cents=1900):
    return {
        "id": uid,
        "customer_id": f"cus_{uid}",
        "payment_method_id": f"pm_{uid}",
        "trial_ends_at": trial_ends_at,
        "price_cents": price_cents,
    }


def charge(user):
    """The PaymentIntent.create call the job should make for this user, as recorded in the call log."""
    return call.create(
        amount=user["price_cents"],
        currency="usd",
        customer=user["customer_id"],
        payment_method=user["payment_method_id"],
        off_session=True,
        confirm=True,
        idempotency_key=f"trial-charge-{user['id']}",
    )


def intent(pi_id, status="succeeded"):
    return types.SimpleNamespace(id=pi_id, status=status)


def card_error(code="card_declined"):
    return stripe.error.CardError("Your card was declined.", None, code)


def connection_error():
    return stripe.error.APIConnectionError("Could not connect to Stripe.")


def rate_limit_error():
    return stripe.error.RateLimitError("Too many requests.", http_status=429)


def summary(charged=0, failed=0, deferred=0, not_due=0):
    return {"charged": charged, "failed": failed, "deferred": deferred, "not_due": not_due}


class ChargeExpiredTrialsTest(unittest.TestCase):
    def setUp(self):
        # One parent mock records repo calls, charge attempts and sleeps in the order they happen,
        # so tests can check the exact sequence (e.g. that each sleep falls between two attempts).
        self.calls = mock.Mock(name="calls")
        self.create = self.calls.create
        self.sleep = self.calls.sleep
        self.repo = types.SimpleNamespace(
            users_on_trial=self.calls.users_on_trial,
            mark_charged=self.calls.mark_charged,
            mark_failed=self.calls.mark_failed,
        )
        self.clock = mock.Mock(spec=["now"])
        self.clock.now.return_value = NOW
        fake_stripe = types.SimpleNamespace(
            PaymentIntent=types.SimpleNamespace(create=self.create),
            error=stripe.error,  # real exception classes, so the job's except clauses match
        )
        for name, replacement in (
            ("stripe", fake_stripe),
            ("time", types.SimpleNamespace(sleep=self.sleep)),
            ("datetime", self.clock),
        ):
            patcher = mock.patch.object(trial_billing, name, replacement)
            patcher.start()
            self.addCleanup(patcher.stop)

    def run_job(self, users, outcomes=()):
        """Run the job over `users`. Successive PaymentIntent.create calls return or raise `outcomes`, in order."""
        self.calls.users_on_trial.return_value = list(users)
        pending = list(outcomes)

        def create(**params):
            if not pending:
                self.fail(f"unexpected PaymentIntent.create call: {params}")
            outcome = pending.pop(0)
            if isinstance(outcome, BaseException):
                raise outcome
            return outcome

        self.create.side_effect = create
        result = trial_billing.charge_expired_trials(self.repo)
        self.assertEqual(pending, [], "the job made fewer PaymentIntent.create calls than expected")
        return result

    # Rule 2: the current time is read once, and a user is due when trial_ends_at <= now.

    def test_user_whose_trial_has_ended_is_charged(self):
        result = self.run_job([make_user(42, price_cents=4900)], [intent("pi_42")])

        self.assertEqual(result, summary(charged=1))
        self.create.assert_called_once_with(
            amount=4900,
            currency="usd",
            customer="cus_42",
            payment_method="pm_42",
            off_session=True,
            confirm=True,
            idempotency_key="trial-charge-42",
        )
        self.calls.mark_charged.assert_called_once_with(42, "pi_42")
        self.calls.mark_failed.assert_not_called()
        self.sleep.assert_not_called()

    def test_user_still_on_trial_is_counted_not_due_and_left_alone(self):
        result = self.run_job([make_user(1, trial_ends_at=TOMORROW)])

        self.assertEqual(result, summary(not_due=1))
        self.assertEqual(self.calls.mock_calls, [call.users_on_trial()])

    def test_trial_ending_exactly_now_is_due(self):
        result = self.run_job([make_user(1, trial_ends_at=NOW)], [intent("pi_1")])

        self.assertEqual(result, summary(charged=1))
        self.calls.mark_charged.assert_called_once_with(1, "pi_1")

    def test_trial_ending_one_microsecond_after_now_is_not_due(self):
        result = self.run_job([make_user(1, trial_ends_at=NOW + timedelta(microseconds=1))])

        self.assertEqual(result, summary(not_due=1))
        self.create.assert_not_called()

    def test_clock_is_read_once_in_utc_before_any_charge(self):
        self.calls.attach_mock(self.clock.now, "now")
        users = [make_user(1), make_user(2, TOMORROW), make_user(3)]

        self.run_job(users, [intent("pi_1"), intent("pi_3")])

        self.clock.now.assert_called_once_with(timezone.utc)
        names = [name for name, _args, _kwargs in self.calls.mock_calls]
        self.assertLess(names.index("now"), names.index("create"))

    def test_due_check_uses_the_time_read_at_the_start_even_if_the_clock_moves(self):
        hours = itertools.count()
        self.clock.now.side_effect = lambda *args, **kwargs: NOW + timedelta(hours=next(hours))
        users = [make_user(1), make_user(2, trial_ends_at=NOW + timedelta(minutes=30))]

        result = self.run_job(users, [intent("pi_1")])

        self.assertEqual(result, summary(charged=1, not_due=1))
        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(users[0]), call.mark_charged(1, "pi_1"),
        ])

    # Rule 3: due users are charged in order with a stable idempotency key.

    def test_due_users_are_charged_in_order_and_not_due_users_skipped(self):
        users = [make_user("a"), make_user("b", TOMORROW), make_user("c"), make_user("d")]

        self.run_job(users, [intent("pi_a"), intent("pi_c"), intent("pi_d")])

        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(users[0]), call.mark_charged("a", "pi_a"),
            charge(users[2]), call.mark_charged("c", "pi_c"),
            charge(users[3]), call.mark_charged("d", "pi_d"),
        ])

    def test_idempotency_key_comes_from_the_user_id(self):
        user = {
            "id": 7,
            "customer_id": "cus_Q1w2e3",
            "payment_method_id": "pm_card_visa",
            "trial_ends_at": YESTERDAY,
            "price_cents": 999,
        }

        self.run_job([user], [intent("pi_7")])

        self.assertEqual(self.create.call_args.kwargs["idempotency_key"], "trial-charge-7")
        self.assertEqual(self.create.call_args.kwargs["customer"], "cus_Q1w2e3")
        self.assertEqual(self.create.call_args.kwargs["payment_method"], "pm_card_visa")

    def test_rerun_on_a_later_night_reuses_the_same_key(self):
        user = make_user(7)
        self.run_job([user], [connection_error(), rate_limit_error(), connection_error()])
        self.clock.now.return_value = NOW + timedelta(days=1)
        self.run_job([user], [intent("pi_7")])
        self.clock.now.return_value = NOW + timedelta(days=2)
        self.run_job([user], [intent("pi_7")])

        keys = [c.kwargs["idempotency_key"] for c in self.create.call_args_list]
        self.assertEqual(keys, ["trial-charge-7"] * 5)

    # Rule 4: the PaymentIntent status decides charged or failed.

    def test_status_other_than_succeeded_marks_failed_with_the_status(self):
        for status in ("requires_action", "requires_payment_method", "canceled"):
            with self.subTest(status=status):
                self.calls.reset_mock()
                user = make_user(5)

                result = self.run_job([user], [intent("pi_5", status)])

                self.assertEqual(result, summary(failed=1))
                self.assertEqual(self.calls.mock_calls, [
                    call.users_on_trial(),
                    charge(user),
                    call.mark_failed(5, status),
                ])

    # Rule 5: a CardError marks the user failed with the error code, with no retry.

    def test_card_error_marks_failed_with_its_code_and_moves_on(self):
        users = [make_user(1), make_user(2)]

        result = self.run_job(users, [card_error("insufficient_funds"), intent("pi_2")])

        self.assertEqual(result, summary(charged=1, failed=1))
        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(users[0]), call.mark_failed(1, "insufficient_funds"),
            charge(users[1]), call.mark_charged(2, "pi_2"),
        ])

    # Rule 6: connection and rate-limit errors are retried, up to 3 attempts, with 1s then 2s sleeps.

    def test_one_transient_error_is_retried_with_the_same_key_after_one_second(self):
        for make_error in (connection_error, rate_limit_error):
            with self.subTest(error=make_error.__name__):
                self.calls.reset_mock()
                user = make_user(3)

                result = self.run_job([user], [make_error(), intent("pi_3")])

                self.assertEqual(result, summary(charged=1))
                self.assertEqual(self.calls.mock_calls, [
                    call.users_on_trial(),
                    charge(user),
                    call.sleep(1),
                    charge(user),
                    call.mark_charged(3, "pi_3"),
                ])

    def test_two_transient_errors_back_off_one_then_two_seconds(self):
        user = make_user(3)

        result = self.run_job([user], [rate_limit_error(), connection_error(), intent("pi_3")])

        self.assertEqual(result, summary(charged=1))
        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(user), call.sleep(1),
            charge(user), call.sleep(2),
            charge(user), call.mark_charged(3, "pi_3"),
        ])

    def test_three_transient_failures_defer_the_user_unmarked_and_move_on(self):
        sequences = {
            "connection errors": (connection_error, connection_error, connection_error),
            "rate limits": (rate_limit_error, rate_limit_error, rate_limit_error),
            "mixed": (connection_error, rate_limit_error, connection_error),
        }
        for label, makers in sequences.items():
            with self.subTest(label):
                self.calls.reset_mock()
                users = [make_user(1), make_user(2)]

                result = self.run_job(users, [make() for make in makers] + [intent("pi_2")])

                self.assertEqual(result, summary(charged=1, deferred=1))
                self.assertEqual(self.calls.mock_calls, [
                    call.users_on_trial(),
                    charge(users[0]), call.sleep(1),
                    charge(users[0]), call.sleep(2),
                    charge(users[0]),
                    charge(users[1]), call.mark_charged(2, "pi_2"),
                ])

    def test_transient_error_then_card_error_marks_failed_with_the_code(self):
        user = make_user(4)

        result = self.run_job([user], [connection_error(), card_error("expired_card")])

        self.assertEqual(result, summary(failed=1))
        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(user), call.sleep(1),
            charge(user), call.mark_failed(4, "expired_card"),
        ])

    def test_transient_errors_then_requires_action_marks_failed_with_the_status(self):
        user = make_user(4)

        result = self.run_job(
            [user], [rate_limit_error(), rate_limit_error(), intent("pi_4", "requires_action")]
        )

        self.assertEqual(result, summary(failed=1))
        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(user), call.sleep(1),
            charge(user), call.sleep(2),
            charge(user), call.mark_failed(4, "requires_action"),
        ])

    # Rule 7: any other exception stops the run, and earlier marks stay in place.

    def test_unexpected_error_stops_the_run_and_keeps_earlier_marks(self):
        error_makers = (
            lambda: stripe.error.InvalidRequestError("No such customer", "customer", code="resource_missing"),
            lambda: stripe.error.StripeError("Something went wrong"),
            lambda: ValueError("boom"),
        )
        for make_error in error_makers:
            error = make_error()
            with self.subTest(error=type(error).__name__):
                self.calls.reset_mock()
                users = [make_user(1), make_user(2), make_user(3), make_user(4)]

                with self.assertRaises(type(error)) as raised:
                    self.run_job(users, [intent("pi_1"), card_error(), error, intent("pi_4")])

                self.assertIs(raised.exception, error)
                self.assertEqual(self.calls.mock_calls, [
                    call.users_on_trial(),
                    charge(users[0]), call.mark_charged(1, "pi_1"),
                    charge(users[1]), call.mark_failed(2, "card_declined"),
                    charge(users[2]),
                ])

    def test_unexpected_error_on_a_retry_stops_the_run(self):
        users = [make_user(1), make_user(2)]
        error = stripe.error.InvalidRequestError("Invalid amount", "amount")

        with self.assertRaises(stripe.error.InvalidRequestError) as raised:
            self.run_job(users, [connection_error(), error, intent("pi_2")])

        self.assertIs(raised.exception, error)
        self.assertEqual(self.calls.mock_calls, [
            call.users_on_trial(),
            charge(users[0]), call.sleep(1),
            charge(users[0]),
        ])

    # Rule 8: the summary counts each outcome.

    def test_summary_counts_every_outcome(self):
        users = [
            make_user("charged-1"),
            make_user("not-due-1", TOMORROW),
            make_user("card"),
            make_user("action"),
            make_user("deferred"),
            make_user("not-due-2", NOW + timedelta(seconds=1)),
            make_user("charged-2", NOW),
        ]
        outcomes = [
            intent("pi_c1"),
            card_error(),
            intent("pi_a", "requires_action"),
            connection_error(), connection_error(), connection_error(),
            intent("pi_c2"),
        ]

        result = self.run_job(users, outcomes)

        self.assertEqual(result, summary(charged=2, failed=2, deferred=1, not_due=2))
        self.assertEqual(self.calls.mark_charged.mock_calls, [
            call("charged-1", "pi_c1"), call("charged-2", "pi_c2"),
        ])
        self.assertEqual(self.calls.mark_failed.mock_calls, [
            call("card", "card_declined"), call("action", "requires_action"),
        ])

    def test_no_users_gives_all_zero_counts(self):
        self.assertEqual(self.run_job([]), summary())
        self.create.assert_not_called()


if __name__ == "__main__":
    unittest.main()
