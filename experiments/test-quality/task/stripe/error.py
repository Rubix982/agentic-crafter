"""Error classes with the same names and constructors as stripe-python's stripe.error module."""


class StripeError(Exception):
    def __init__(self, message=None, http_body=None, http_status=None, json_body=None, headers=None, code=None):
        super().__init__(message)
        self.user_message = message
        self.http_status = http_status
        self.code = code


class CardError(StripeError):
    def __init__(self, message, param, code, http_body=None, http_status=None, json_body=None, headers=None):
        super().__init__(message, http_body, http_status, json_body, headers, code)
        self.param = param


class APIConnectionError(StripeError):
    pass


class RateLimitError(StripeError):
    pass


class InvalidRequestError(StripeError):
    def __init__(self, message, param, code=None, http_body=None, http_status=None, json_body=None, headers=None):
        super().__init__(message, http_body, http_status, json_body, headers, code)
        self.param = param
