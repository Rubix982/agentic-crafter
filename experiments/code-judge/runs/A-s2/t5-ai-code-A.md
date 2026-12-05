**Don't merge it yet.** The tests passing doesn't prove much here, because the bugs are in cases tests rarely cover. The most serious one is that this code can charge a customer twice.

## Problems, worst first

**1. It can double-charge (blocker).** It retries a `POST /v1/charges` after any network error or 5xx. A timeout or a 502 doesn't tell you the charge failed. The provider may have processed it and then lost the response. Retrying creates a second charge. Most payment providers support an `Idempotency-Key` header for exactly this reason. Generate the key **once per logical charge**, outside the retry loop, and send the same key on every attempt. If your provider doesn't support idempotency keys, don't automatically retry ambiguous failures at all. Only retry errors where the request clearly never got sent (e.g., the connection was refused), and handle everything else by checking the charge's status with the provider.

**2. It ignores `ctx`.** `fn` never gets the context, `client.Post` doesn't use one, and `time.Sleep` can't be cancelled. If a request is cancelled or hits its deadline, this keeps going for up to about 3 seconds of sleeps plus 5 HTTP timeouts.

**3. It leaks connections.** When it retries after a 5xx, it never closes or drains `resp.Body`. Under load, that uses up your connection pool.

**4. The backoff is wrong.** `i*i*100ms` gives sleeps of 0, 100, 400, 900 and 1600ms:
- The first retry happens immediately.
- It sleeps 1.6s after the last attempt for no reason.
- There's no jitter, so when the provider goes down, all your instances retry at the same moments.

**5. It picks the wrong statuses.** It doesn't retry 429 (rate limited), which is one of the most common errors worth retrying. It does retry 501, which will never succeed. Also, if the final attempt returns a 5xx, it returns that response with a nil error, so callers have to check for that case themselves.

One thing it gets right: `bytes.NewReader(body)` is created inside the closure, so each attempt gets a fresh request body.

## A safer version

```go
func WithRetry(ctx context.Context, do func(context.Context) (*http.Response, error)) (*http.Response, error) {
	const maxAttempts = 4
	var lastErr error
	for attempt := 0; attempt < maxAttempts; attempt++ {
		if attempt > 0 {
			backoff := (100 * time.Millisecond) << attempt         // 200ms, 400ms, 800ms
			backoff += time.Duration(rand.Int63n(int64(backoff))) // jitter
			t := time.NewTimer(backoff)
			select {
			case <-ctx.Done():
				t.Stop()
				return nil, ctx.Err()
			case <-t.C:
			}
		}
		resp, err := do(ctx)
		if err != nil {
			lastErr = err
			continue
		}
		if !retryable(resp.StatusCode) || attempt == maxAttempts-1 {
			return resp, nil // caller handles non-2xx
		}
		io.Copy(io.Discard, resp.Body)
		resp.Body.Close()
		lastErr = fmt.Errorf("provider returned %d", resp.StatusCode)
	}
	return nil, lastErr
}

func retryable(code int) bool {
	return code == http.StatusTooManyRequests ||
		code == http.StatusBadGateway ||
		code == http.StatusServiceUnavailable ||
		code == http.StatusGatewayTimeout ||
		code == http.StatusInternalServerError // only safe with an idempotency key
}
```

How to call it:

```go
key := order.IdempotencyKey // generated once and stored with the order
resp, err := WithRetry(ctx, func(ctx context.Context) (*http.Response, error) {
	req, err := http.NewRequestWithContext(ctx, http.MethodPost,
		providerURL+"/v1/charges", bytes.NewReader(body))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Idempotency-Key", key)
	return client.Do(req)
})
```

Store the key with the order rather than generating it in the request handler. That way, if your process crashes or a job gets re-queued, the next try reuses the same key and the provider recognizes it as the same charge. Also consider honoring the `Retry-After` header on 429s.

## Before merging

- **Check whether the provider has an official Go SDK.** Many (Stripe, Adyen, etc.) already handle retries with idempotency keys, and that's less code for ten engineers to maintain. For general-purpose retries elsewhere, `hashicorp/go-retryablehttp` is well tested.
- **Add tests for the cases that matter**, using `httptest.Server`:
  - It returns 503 then 200: assert that both requests carried the same `Idempotency-Key`.
  - The context is cancelled during backoff: assert it returns quickly with `ctx.Err()`.
  - It returns 400: assert there's no retry.
  - It returns 429: assert it retries.
- **Turn on the `bodyclose` linter** (it's in golangci-lint). It would have caught the leak.

Once the idempotency key is in place, this is a reasonable thing to merge. Without it, I'd block it.