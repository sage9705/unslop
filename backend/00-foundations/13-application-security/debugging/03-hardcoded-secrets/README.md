# Debugging 03: Hardcoded Secrets

*`00-foundations/13-application-security/debugging/03-hardcoded-secrets/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"A developer put `DB_PASSWORD` and `API_SIGNING_KEY` directly in [`config.py`](./config.py) and committed it to Git!"

## Reproduce It

```bash
python config.py
```

## Expected Behavior

- Secrets must be loaded from environment variables (`os.environ`), failing fast if missing.
- Never hardcode default fallback secrets in code.
- If a real secret was ever committed to Git, it must be **rotated** immediately—simply deleting the line in a new commit leaves the old secret in Git history.

## Investigate

1. Inspect [`config.py`](./config.py).
2. Replace hardcoded credentials with `os.environ` lookups and explicit missing-secret validation.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Read `os.environ.get("API_SIGNING_KEY")` and raise `RuntimeError` if empty; document required variables in a `.env.example` and keep `.env` in `.gitignore`.

</details>

## Self Check

Running `config.py` without `API_SIGNING_KEY` set raises `RuntimeError`, and running with `API_SIGNING_KEY=...` loads it cleanly.
