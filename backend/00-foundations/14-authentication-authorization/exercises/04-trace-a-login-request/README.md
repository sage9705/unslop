# Exercise 04: Trace a Login Request

*`00-foundations/14-authentication-authorization/exercises/04-trace-a-login-request/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Do

Trace `POST /auth/login` step-by-step from receiving the JSON body to returning `Set-Cookie` and `200 OK`—and trace the failure paths for: (a) unknown email, (b) wrong password, (c) `status == "suspended"`.
