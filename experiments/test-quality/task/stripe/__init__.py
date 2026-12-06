"""A stand-in for the stripe library, with the names this job uses. It makes no network calls:
PaymentIntent.create always raises, so tests must replace it."""
from . import error

api_key = None


class PaymentIntent:
    """Real calls return a PaymentIntent with .id (e.g. "pi_123") and .status ("succeeded", "requires_action", ...)."""

    @classmethod
    def create(cls, **params):
        raise RuntimeError("stripe stand-in: no network here; replace stripe.PaymentIntent.create in tests")
