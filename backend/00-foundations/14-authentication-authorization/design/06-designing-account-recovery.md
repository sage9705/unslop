# Design Task 06: Designing Account Recovery

*`00-foundations/14-authentication-authorization/design/06-designing-account-recovery.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Your Task

Design a safe password-reset flow (`POST /auth/password/forgot` and `POST /auth/password/reset`):
1. Define the `password_reset_tokens` table (`id`, `user_id`, `token_hash`, `created_at`, `expires_at`, `used_at`).
2. Specify token entropy, expiration window (e.g., 15 minutes), and single-use enforcement.
3. Explain how you prevent account enumeration on `/forgot`.
4. Specify what happens to all active `sessions` for that user once the password is reset.
