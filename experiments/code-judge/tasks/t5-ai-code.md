An AI assistant wrote this retry helper for our calls to the payment provider, and the tests pass. Can I merge it? We're a Go shop of about ten engineers.

```go
func WithRetry(ctx context.Context, fn func() (*http.Response, error)) (*http.Response, error) {
	var resp *http.Response
	var err error
	for i := 0; i < 5; i++ {
		resp, err = fn()
		if err == nil && resp.StatusCode < 500 {
			return resp, nil
		}
		time.Sleep(time.Duration(i*i) * 100 * time.Millisecond)
	}
	return resp, err
}

// used like this:
resp, err := WithRetry(ctx, func() (*http.Response, error) {
	return client.Post(providerURL+"/v1/charges", "application/json", bytes.NewReader(body))
})
```
