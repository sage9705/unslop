# Required Test Matrix

*`00-foundations/14-authentication-authorization/projects/01-authenticated-task-management-api/tests/`, part of [Unslop](https://github.com/sage9705/unslop)*

Your project is complete once automated `unittest` tests cover all 14 scenarios below:

| Scenario | Expected behavior |
|---|---|
| Valid registration | Account created (`201`), `password_hash` omitted |
| Duplicate registration | Rejected (`409`) |
| Valid login | Session created, `Set-Cookie` returned (`200`) |
| Invalid credentials | Authentication fails (`401`), generic message |
| Expired session | Request rejected (`401`) |
| Revoked session | Request rejected (`401`) |
| Logout | Session invalidated on server, cookie cleared |
| Unauthenticated request | Protected endpoint denies access (`401`) |
| User accesses own task | Access allowed (`200`) |
| User accesses another user's task | Access denied (`403`) |
| Member attempts admin action | Access denied (`403`) |
| Admin performs permitted action | Access allowed (`200`) |
| Expired reset token | Password reset rejected (`400`) |
| Reused reset token | Password reset rejected (`400`) |
