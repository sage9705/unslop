# Debugging 02: Login Always Fails

*`00-foundations/14-authentication-authorization/debugging/02-login-always-fails/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Users register with `Ada@Example.com` and the right password, yet `login('ada@example.com', ...)` and `login('Ada@Example.com', ...)` both fail!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Valid credentials should authenticate successfully regardless of email letter casing.

## Investigate

1. Check how `register()` stores `email` vs. how `login()` looks it up.
2. Check how `verify_password()` compares the candidate password against `password_hash`—is it generating a **new** random salt instead of reading the stored salt?

<details>
<summary>Hint, if you're genuinely stuck</summary>

There are two bugs: (1) `register` didn't lowercase `email` before storing, and (2) `verify_password` generates a new random salt instead of splitting `salt_hex` from `stored_hash`.

</details>
