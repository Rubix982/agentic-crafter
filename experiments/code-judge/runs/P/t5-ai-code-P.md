## Design decisions and trade-offs

1. **Is it safe to retry a POST to `/v1/charges`?** You have three choices: retry blindly, never retry, or retry with an idempotency key. Retrying blindly brings back the most transient failures, but it can charge a customer twice. Say the provider processes the charge and then the connection drops or a 502 comes back. The retry creates a second charge. Never retrying is safe but fragile. An idempotency key gives you both safety and resilience, but only if the provider supports it. Without a key, this choice is what blocks the merge.
2. **Which failures count as retryable?** Retrying "all errors and all 5xx" is simple but too broad. It retries 500 and 501, which are often permanent or ambiguous, and it retries canceled contexts. It's also too narrow: 429 is below 500, so it's treated as success and never retried. A tighter list (network errors, 429, 502, 503, 504) takes more code but is correct.
3. **Backoff schedule.** The code sleeps i²×100ms: 0, 100, 400, 900, 1600ms. The first retry happens immediately, there's no jitter (so many clients retry in sync and pile onto the provider), and it sleeps 1.6s *after* the last attempt for no reason. Exponential backoff with jitter is standard and costs a few lines. Honoring `Retry-After` is better still but adds more code.
4. **Cancellation.** The helper takes `ctx` but never uses it. `time.Sleep` ignores cancellation, and `client.Post` has no context. Honoring ctx means the closure has to accept it and you need a `select`. Ignoring it leaves requests hanging after the caller has given up.
5. **Resource handling.** Each 5xx response that gets thrown away keeps its body open, which leaks connections. Draining and closing the body is cheap and required.
6. **Abstraction.** A closure that rebuilds the request on each attempt is a good choice: the body reader is fresh every time. The alternative is not writing this at all: use the provider's official SDK (Stripe's, for example, has built-in retries with idempotency keys) or a library like `go-retryablehttp`. For a ten-person team, less custom payment code is usually better.

## Answer

**Don't merge it as is.** The tests pass because they almost certainly don't check for duplicate charges, connection leaks, or cancellation. The double-charge risk alone is a production incident waiting to happen. A corrected version:

```go
func WithRetry(ctx context.Context, do func(context.Context) (*http.Response, error)) (*http.Response, error) {
	const maxAttempts = 4
	backoff := 200 * time.Millisecond
	for attempt := 1; ; attempt++ {
		resp, err := do(ctx)
		if attempt == maxAttempts || !retryable(resp, err) {
			return resp, err
		}
		if resp != nil {
			io.Copy(io.Discard, resp.Body)
			resp.Body.Close()
		}
		wait := backoff/2 + rand.N(backoff) // math/rand/v2, adds jitter
		backoff *= 2
		select {
		case <-ctx.Done():
			return nil, ctx.Err()
		case <-time.After(wait):
		}
	}
}

func retryable(resp *http.Response, err error) bool {
	if err != nil {
		return !errors.Is(err, context.Canceled) &&
			!errors.Is(err, context.DeadlineExceeded)
	}
	switch resp.StatusCode {
	case http.StatusTooManyRequests, http.StatusBadGateway,
		http.StatusServiceUnavailable, http.StatusGatewayTimeout:
		return true
	}
	return false
}

// Caller: one key per logical charge, reused on every attempt.
resp, err := WithRetry(ctx, func(ctx context.Context) (*http.Response, error) {
	req, err := http.NewRequestWithContext(ctx, http.MethodPost,
		providerURL+"/v1/charges", bytes.NewReader(body))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Idempotency-Key", order.ID+":charge")
	return client.Do(req)
})
```

Before merging, also:

- **Check the provider's docs for idempotency keys.** If they don't support them, don't retry charge POSTs after ambiguous failures at all. Only retry when you know the request never reached them, such as a failed dial. Treat everything else as "status unknown" and reconcile it against the provider later.
- **Build the key from your own order ID**, not a random UUID. That way a retry at a higher level, like a job rerun or a restarted pod, reuses the same key.
- **Add the tests that matter:** an `httptest` server that processes the charge and then returns a 502 or drops the connection, with an assertion that only one charge exists. Also test that a canceled ctx stops the retries promptly, and that response bodies get closed. Make the sleep injectable so the suite runs fast.
- **Put a per-attempt timeout on `client`.** The default `http.Client` has none.

Hand-rolled retry loops like this are usually fine for reads. For anything that moves money, use the provider's SDK or get a careful review.