"""Validity check for the brittleness measure: tests written to be coupled to the original's form.
Each should pass on the original and fail on at least one rewrite."""
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest import mock

import trial_billing

NOW = datetime(2026, 3, 1, tzinfo=timezone.utc)


class Coupled(unittest.TestCase):
    def setUp(self):
        self.repo = mock.Mock()
        self.repo.users_on_trial.return_value = [{"id": "u1", "customer_id": "c", "payment_method_id": "p",
                                                  "trial_ends_at": NOW - timedelta(days=1), "price_cents": 100}]

    @mock.patch("trial_billing.time.sleep")
    @mock.patch("trial_billing.stripe.PaymentIntent.create", return_value=SimpleNamespace(id="pi", status="succeeded"))
    @mock.patch("trial_billing.datetime")
    def test_repo_called_positionally(self, dt, create, sleep):
        dt.now.return_value = NOW
        trial_billing.charge_expired_trials(self.repo)
        self.repo.mark_charged.assert_called_once_with("u1", "pi")      # breaks on keyword calls (v1)

    @mock.patch("trial_billing.stripe.PaymentIntent.create", return_value=SimpleNamespace(id="pi", status="succeeded"))
    @mock.patch("trial_billing.datetime")
    def test_clock_called_positionally(self, dt, create):
        dt.now.return_value = NOW
        trial_billing.charge_expired_trials(self.repo)
        dt.now.assert_called_once_with(timezone.utc)                    # breaks on now(tz=...) (v1)

    def test_backoff_constant(self):
        self.assertEqual(trial_billing.BACKOFF, (1, 2))                 # breaks where the constant is renamed (v2, v3)


if __name__ == "__main__":
    unittest.main()
