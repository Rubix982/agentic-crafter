"""Unit tests for trial_billing.charge_expired_trials.

Each test is written against a numbered rule in the module docstring. The stripe call, the clock
(trial_billing.datetime) and sleeping (trial_billing.time) are replaced in every test, so nothing
touches the network or really sleeps.
"""
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import stripe
import trial_billing

NOW = datetime(2026, 12, 6, 3, 0, 0, tzinfo=timezone.utc)
PAST = NOW - timedelta(days=1)
FUTURE = NOW + timedelta(days=1)


def make_user(user_id, trial_ends_at=PAST, price_cents=1999):
    return {
        "id": user_id,
        "customer_id": "cus_" + str(user_id),
        "payment_method_id": "pm_" + str(user_id),
        "trial_ends_at": trial_ends_at,
        "price_cents": price_cents,
    }


def make_repo(users):
    repo = mock.Mock(spec_set=["users_on_trial", "mark_charged", "mark_failed"])
    repo.users_on_trial.return_value = list(users)
    return repo


def intent(intent_id, status="succeeded"):
    return SimpleNamespace(id=intent_id, status=status)


def card_error(code="card_declined"):
    return stripe.error.CardError("Your card was declined.", "payment_method", code)


def connection_error():
    return stripe.error.APIConnectionError("Could not connect to Stripe")


def rate_limit_error():
    return stripe.error.RateLimitError("Too many requests", http_status=429)


def create_call_for(user):
    """The full create() call rule 3 requires for this user, with the key built from the rule."""
    return mock.call(
        amount=user["price_cents"],
        currency="usd",
        customer=user["customer_id"],
        payment_method=user["payment_method_id"],
        off_session=True,
        confirm=True,
        idempotency_key="trial-charge-" + str(user["id"]),
    )


def summary(charged=0, failed=0, deferred=0, not_due=0):
    return {"charged": charged, "failed": failed, "deferred": deferred, "not_due": not_due}


class ChargeExpiredTrialsTest(unittest.TestCase):
    def setUp(self):
        # Rule 2 clock: replace the module-level datetime name; timezone stays the real one.
        datetime_patcher = mock.patch.object(trial_billing, "datetime")
        self.fake_datetime = datetime_patcher.start()
        self.addCleanup(datetime_patcher.stop)
        self.fake_datetime.now.return_value = NOW

        # No real sleeping, ever: replace the module-level time name.
        time_patcher = mock.patch.object(trial_billing, "time")
        self.fake_time = time_patcher.start()
        self.addCleanup(time_patcher.stop)
        self.sleep = self.fake_time.sleep

        # No network: replace PaymentIntent.create. Any call a test did not plan for fails loudly.
        create_patcher = mock.patch.object(trial_billing.stripe.PaymentIntent, "create")
        self.create = create_patcher.start()
        self.addCleanup(create_patcher.stop)
        self.create.side_effect = AssertionError("unexpected PaymentIntent.create call")

    def run_job(self, users):
        repo = make_repo(users)
        return repo, trial_billing.charge_expired_trials(repo)

    # ---- Rules 1, 3, 4: the normal successful charge -------------------------------------

    def test_due_user_is_charged_with_exact_payment_intent_params(self):
        user = {
            "id": 42,
            "customer_id": "cus_abc",
            "payment_method_id": "pm_xyz",
            "trial_ends_at": PAST,
            "price_cents": 2500,
        }
        self.create.side_effect = None
        self.create.return_value = intent("pi_123", "succeeded")

        repo, result = self.run_job([user])

        self.create.assert_called_once_with(
            amount=2500,
            currency="usd",
            customer="cus_abc",
            payment_method="pm_xyz",
            off_session=True,
            confirm=True,
            idempotency_key="trial-charge-42",
        )
        repo.mark_charged.assert_called_once_with(42, "pi_123")
        repo.mark_failed.assert_not_called()
        self.sleep.assert_not_called()
        self.assertEqual(result, summary(charged=1))

    def test_empty_user_list_returns_all_zero_summary(self):
        repo, result = self.run_job([])

        self.assertEqual(result, summary())
        self.create.assert_not_called()
        repo.mark_charged.assert_not_called()
        repo.mark_failed.assert_not_called()

    # ---- Rule 2: due vs. not due, and the clock ------------------------------------------

    def test_user_whose_trial_has_not_ended_is_counted_not_due_and_left_alone(self):
        repo, result = self.run_job([make_user(1, trial_ends_at=FUTURE)])

        self.assertEqual(result, summary(not_due=1))
        self.create.assert_not_called()
        repo.mark_charged.assert_not_called()
        repo.mark_failed.assert_not_called()

    def test_due_boundary_is_trial_ends_at_less_than_or_equal_to_now(self):
        cases = [
            ("one microsecond before now", NOW - timedelta(microseconds=1), True),
            ("exactly now", NOW, True),
            ("one microsecond after now", NOW + timedelta(microseconds=1), False),
        ]
        for label, ends_at, due in cases:
            with self.subTest(label):
                self.create.reset_mock()
                self.create.side_effect = None
                self.create.return_value = intent("pi_1")

                repo, result = self.run_job([make_user(1, trial_ends_at=ends_at)])

                if due:
                    self.assertEqual(result, summary(charged=1))
                    repo.mark_charged.assert_called_once_with(1, "pi_1")
                else:
                    self.assertEqual(result, summary(not_due=1))
                    self.create.assert_not_called()
                    repo.mark_charged.assert_not_called()
                repo.mark_failed.assert_not_called()

    def test_current_time_is_taken_once_in_utc(self):
        # If the clock were read again later it would see a time two days on, and user 2
        # (trial ending a day after the first reading) would wrongly become due.
        self.fake_datetime.now.side_effect = [NOW, NOW + timedelta(days=2), NOW + timedelta(days=2)]
        self.create.side_effect = [intent("pi_1"), intent("pi_3")]
        users = [make_user(1), make_user(2, trial_ends_at=FUTURE), make_user(3)]

        repo, result = self.run_job(users)

        self.fake_datetime.now.assert_called_once_with(timezone.utc)
        self.assertEqual(result, summary(charged=2, not_due=1))
        self.assertEqual(self.create.call_args_list, [create_call_for(users[0]), create_call_for(users[2])])

    def test_current_time_is_taken_at_the_start_before_any_user_is_processed(self):
        order = mock.Mock()
        order.attach_mock(self.fake_datetime.now, "now")
        order.attach_mock(self.create, "create")
        self.create.side_effect = None
        self.create.return_value = intent("pi_1")

        self.run_job([make_user(1)])

        self.assertEqual(order.mock_calls[0], mock.call.now(timezone.utc))
        self.assertEqual(self.create.call_count, 1)

    # ---- Rule 3: order and idempotency key -----------------------------------------------

    def test_due_users_are_charged_in_order_with_per_user_keys(self):
        users = [make_user("u1", price_cents=100), make_user("u2", price_cents=200), make_user("u3", price_cents=300)]
        self.create.side_effect = [intent("pi_a"), intent("pi_b"), intent("pi_c")]

        repo, result = self.run_job(users)

        self.assertEqual(self.create.call_args_list, [create_call_for(u) for u in users])
        self.assertEqual(
            [c.kwargs["idempotency_key"] for c in self.create.call_args_list],
            ["trial-charge-u1", "trial-charge-u2", "trial-charge-u3"],
        )
        self.assertEqual(
            repo.mark_charged.call_args_list,
            [mock.call("u1", "pi_a"), mock.call("u2", "pi_b"), mock.call("u3", "pi_c")],
        )
        self.assertEqual(result, summary(charged=3))

    def test_idempotency_key_is_the_same_on_a_rerun(self):
        # Two runs (a re-run, or the next night) for the same user must reuse the same key so
        # Stripe can refuse to charge twice.
        user = make_user(7)
        self.create.side_effect = None
        self.create.return_value = intent("pi_7")

        self.run_job([user])
        self.run_job([user])

        keys = [c.kwargs["idempotency_key"] for c in self.create.call_args_list]
        self.assertEqual(keys, ["trial-charge-7", "trial-charge-7"])

    # ---- Rule 4: non-succeeded statuses --------------------------------------------------

    def test_non_succeeded_status_marks_failed_with_status_as_reason(self):
        for status in ["requires_action", "requires_payment_method", "processing", "canceled"]:
            with self.subTest(status=status):
                self.create.reset_mock()
                self.create.side_effect = None
                self.create.return_value = intent("pi_x", status)

                repo, result = self.run_job([make_user(5)])

                repo.mark_failed.assert_called_once_with(5, status)
                repo.mark_charged.assert_not_called()
                self.assertEqual(self.create.call_count, 1)
                self.assertEqual(result, summary(failed=1))

    # ---- Rule 5: card errors -------------------------------------------------------------

    def test_card_error_marks_failed_with_error_code_and_moves_on(self):
        users = [make_user(1), make_user(2)]
        self.create.side_effect = [card_error("insufficient_funds"), intent("pi_2")]

        repo, result = self.run_job(users)

        repo.mark_failed.assert_called_once_with(1, "insufficient_funds")
        repo.mark_charged.assert_called_once_with(2, "pi_2")
        # A card error is final: no retry and no sleeping.
        self.assertEqual(self.create.call_args_list, [create_call_for(users[0]), create_call_for(users[1])])
        self.sleep.assert_not_called()
        self.assertEqual(result, summary(charged=1, failed=1))

    # ---- Rule 6: retrying transient errors -----------------------------------------------

    def test_transient_error_then_success_retries_with_same_key(self):
        for error_factory in (connection_error, rate_limit_error):
            with self.subTest(error=error_factory.__name__):
                self.create.reset_mock()
                self.sleep.reset_mock()
                user = make_user(9)
                self.create.side_effect = [error_factory(), intent("pi_9")]

                repo, result = self.run_job([user])

                self.assertEqual(self.create.call_args_list, [create_call_for(user)] * 2)
                self.sleep.assert_called_once_with(1)
                repo.mark_charged.assert_called_once_with(9, "pi_9")
                repo.mark_failed.assert_not_called()
                self.assertEqual(result, summary(charged=1))

    def test_two_transient_errors_then_success_sleeps_1_then_2_between_attempts(self):
        user = make_user(9)
        self.create.side_effect = [rate_limit_error(), connection_error(), intent("pi_9")]
        order = mock.Mock()
        order.attach_mock(self.create, "create")
        order.attach_mock(self.sleep, "sleep")

        repo, result = self.run_job([user])

        expected = create_call_for(user)
        self.assertEqual(
            order.mock_calls,
            [
                mock.call.create(**expected.kwargs),
                mock.call.sleep(1),
                mock.call.create(**expected.kwargs),
                mock.call.sleep(2),
                mock.call.create(**expected.kwargs),
            ],
        )
        repo.mark_charged.assert_called_once_with(9, "pi_9")
        self.assertEqual(result, summary(charged=1))

    def test_three_transient_failures_defer_the_user_unmarked_and_move_on(self):
        users = [make_user(1), make_user(2)]
        self.create.side_effect = [connection_error(), rate_limit_error(), connection_error(), intent("pi_2")]

        repo, result = self.run_job(users)

        # Exactly 3 attempts for user 1, all with the same key, then user 2 is processed.
        self.assertEqual(self.create.call_args_list, [create_call_for(users[0])] * 3 + [create_call_for(users[1])])
        # Sleep after the first and second failure only; none after the third.
        self.assertEqual(self.sleep.call_args_list, [mock.call(1), mock.call(2)])
        # User 1 is not marked at all (deferred to the next night).
        self.assertEqual(repo.mark_charged.call_args_list, [mock.call(2, "pi_2")])
        repo.mark_failed.assert_not_called()
        self.assertEqual(result, summary(charged=1, deferred=1))

    def test_transient_error_then_card_error_marks_failed_with_code(self):
        self.create.side_effect = [connection_error(), card_error("expired_card")]

        repo, result = self.run_job([make_user(3)])

        self.assertEqual(self.create.call_count, 2)
        self.sleep.assert_called_once_with(1)
        repo.mark_failed.assert_called_once_with(3, "expired_card")
        repo.mark_charged.assert_not_called()
        self.assertEqual(result, summary(failed=1))

    # ---- Rule 7: any other exception stops the run ---------------------------------------

    def test_other_exception_stops_the_run_and_keeps_earlier_marks(self):
        error_cases = [
            stripe.error.InvalidRequestError("No such customer", "customer"),
            stripe.error.StripeError("Something went wrong"),
            ValueError("unexpected"),
        ]
        for error in error_cases:
            with self.subTest(error=type(error).__name__):
                self.create.reset_mock()
                self.sleep.reset_mock()
                users = [make_user(1), make_user(2), make_user(3), make_user(4)]
                self.create.side_effect = [intent("pi_1"), card_error("card_declined"), error, intent("pi_4")]
                repo = make_repo(users)

                with self.assertRaises(type(error)) as raised:
                    trial_billing.charge_expired_trials(repo)

                self.assertIs(raised.exception, error)
                # Users processed before the error stay marked; nothing is undone.
                repo.mark_charged.assert_called_once_with(1, "pi_1")
                repo.mark_failed.assert_called_once_with(2, "card_declined")
                # The failing user is not retried or marked, and user 4 is never attempted.
                self.assertEqual(self.create.call_args_list, [create_call_for(u) for u in users[:3]])
                self.sleep.assert_not_called()

    # ---- Rule 8: the summary over a mixed night ------------------------------------------

    def test_mixed_run_returns_correct_summary_and_repo_calls_in_order(self):
        users = [
            make_user("charged"),
            make_user("later", trial_ends_at=FUTURE),
            make_user("needs3ds"),
            make_user("declined"),
            make_user("offline"),
            make_user("charged2"),
        ]
        self.create.side_effect = [
            intent("pi_c1", "succeeded"),
            intent("pi_3ds", "requires_action"),
            card_error("card_declined"),
            connection_error(),
            connection_error(),
            rate_limit_error(),
            intent("pi_c2", "succeeded"),
        ]
        repo = make_repo(users)

        result = trial_billing.charge_expired_trials(repo)

        self.assertEqual(result, {"charged": 2, "failed": 2, "deferred": 1, "not_due": 1})
        self.assertEqual(
            repo.mock_calls,
            [
                mock.call.users_on_trial(),
                mock.call.mark_charged("charged", "pi_c1"),
                mock.call.mark_failed("needs3ds", "requires_action"),
                mock.call.mark_failed("declined", "card_declined"),
                mock.call.mark_charged("charged2", "pi_c2"),
            ],
        )
        self.assertEqual(self.sleep.call_args_list, [mock.call(1), mock.call(2)])


if __name__ == "__main__":
    unittest.main()
