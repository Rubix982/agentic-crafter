# Project style profile (STYLE.md)

This project has chosen these settings. Follow them in new and changed code unless the request says otherwise.

1. Parse untrusted input once, at the boundary, into typed values (dataclasses). Code past the boundary does not check the same things again.
2. Expected failures (bad input, a declined card, a missing record) are returned as values: return a `Result` that is either `Ok(value)` or `Err(reason)`. Raise exceptions only for bugs.
3. No boolean flag parameters. If a function would take a flag that switches behaviour, write two functions.
4. Pass dependencies in (clients, clocks, file handles, the current time). Business functions never create them or call `datetime.now()` themselves.
5. Tolerate duplication until the third use. Do not extract a shared helper for two similar cases.
