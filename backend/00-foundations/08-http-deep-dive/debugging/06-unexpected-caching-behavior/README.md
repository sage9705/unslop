# Debugging: Unexpected Caching Behavior

*`00-foundations/08-http-deep-dive/debugging/06-unexpected-caching-behavior/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"The client keeps getting old data. Or it keeps re-fetching data it should cache."

## Reproduce It

```bash
curl -v http://localhost:8000/products
curl -v http://localhost:8000/products
```

The second request should use the cache (304 or no request), but it re-fetches (200 every time). Or the first response has no `Cache-Control` and the client does not cache it.

## Investigate

1. Did you set `Cache-Control` on the response? Without it, the client does not know how long to cache.
2. Did you set `ETag`? Without it, the client cannot validate with `If-None-Match`.
3. Is `Cache-Control: no-cache` or `no-store` set accidentally? That prevents caching.
4. Is `max-age` too short? The data expires immediately.

## Fix It

1. Add `Cache-Control: max-age=60` (or appropriate) to cacheable GET responses.
2. Add `ETag: "v1"` for validation.
3. Remove accidental `no-cache` or `no-store`.
4. Confirm with `curl -v -H "If-None-Match: \"v1\""` that the server returns 304.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`no-cache` does not mean "don't cache." It means "validate before reuse." `no-store` means "never cache." Use `max-age` for simple caching.

</details>

## Self Check

```bash
curl -v http://localhost:8000/products
curl -v -H "If-None-Match: \"v1\"" http://localhost:8000/products
```

First returns 200 with `Cache-Control` and `ETag`. Second returns 304 Not Modified.
