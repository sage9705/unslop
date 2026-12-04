# Project Requirements: Secure Task Management API

*`00-foundations/13-application-security/projects/01-secure-task-management-api/requirements/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Security Requirements

1. **Parameterized SQL:** Zero f-string or concatenated SQL queries; `ORDER BY` uses an explicit allowlist.
2. **Input Validation:** Strict type, length, and enum checks on all JSON bodies and query parameters.
3. **Access Control (Ownership):** Every project/task read, update, or delete verifies `owner_id == current_user_id`, returning `403` (or `404`) when unauthorized.
4. **Password & Secret Hygiene:** Hash any stored passwords with `hashlib.scrypt` + unique random salt; load secrets from environment variables (never hardcoded); never return `password_hash` or stack traces in HTTP responses.
5. **Security Headers:** Include `X-Content-Type-Options: nosniff` on responses.
6. **Abuse Prevention:** Enforce a basic rate limiter returning `429 Too Many Requests` when exceeded.
7. **Security Tests (`tests/security/`):** Write automated `unittest` tests verifying:
   - SQL injection payloads (`' OR '1'='1`) do not alter query results.
   - Invalid inputs are rejected with `400`.
   - Unauthorized user access to another user's project/task is denied.
   - `password_hash` and tracebacks never appear in API responses.
   - Rate limiting triggers `429` after the threshold.
