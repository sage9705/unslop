# Project Requirements: Resilient Task API

*`00-foundations/12-error-handling-reliability/projects/01-resilient-task-api/requirements/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Requirements

1. **Input validation:** Reject malformed JSON and invalid fields with `400` and structured `details`.
2. **Consistent error responses:** Every `4xx` and `5xx` uses `{"error": {"code": ..., "message": ..., "details": ...}}`.
3. **Database integrity:** Enforce `PRAGMA foreign_keys = ON`, handle `sqlite3.IntegrityError` (e.g., duplicate email → `409`), and wrap multi-step writes in `with conn:` transactions so failures roll back cleanly.
4. **No leaked internals:** Never send Python tracebacks or raw SQLite error strings to HTTP clients.
5. **Diagnostic logging:** Use Python's `logging` module (`logger.exception`) for unexpected errors with operation context (no secrets).
6. **Resource cleanup:** Use `with` or `try...finally` for all file handles and database connections.
7. **Timeouts & safe retries:** Set timeouts on simulated external calls, retry only transient failures with a strict attempt limit, and protect non-idempotent creation with an `Idempotency-Key` check.
8. **Automated failure tests:** Write `unittest` tests covering validation failures, `404`s, transaction rollbacks, and retry behavior.
