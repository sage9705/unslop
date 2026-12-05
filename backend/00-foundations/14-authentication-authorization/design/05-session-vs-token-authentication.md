# Design Task 05: Session vs. Token Authentication

*`00-foundations/14-authentication-authorization/design/05-session-vs-token-authentication.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Your Task

Write a reasoned comparison between **server-side sessions (with `HttpOnly` cookies)** and **stateless JWT bearer tokens** for the Task Management API:
1. Compare them on: revocation/logout, XSS exposure, CSRF risk, storage/lookup cost, and mobile/CLI support.
2. Explain **why** this project chooses server-side sessions as its primary browser authentication mechanism instead of jumping straight to JWTs.
3. Describe one scenario where adding short-lived access + refresh tokens later would make sense.
