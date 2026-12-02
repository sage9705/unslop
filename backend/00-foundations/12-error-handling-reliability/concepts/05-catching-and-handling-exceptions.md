# Catching and Handling Exceptions

*`00-foundations/12-error-handling-reliability/concepts/05-catching-and-handling-exceptions.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you catch exceptions in Python without accidentally hiding bugs?

---

## Python's Exception Tools

```python
try:
    data = json.loads(raw_body)
except json.JSONDecodeError:
    return send_error(400, "INVALID_JSON", "Body must be valid JSON.")
else:
    # Runs only if NO exception was raised in try
    process_task(data)
finally:
    # Always runs, whether an exception occurred or not
    cleanup()
```

You can also raise your own exceptions with `raise ValueError("Title is required.")`.

---

## Catch Specific Exceptions, Not Everything

> Catch an exception when you can do something meaningful about it.

Compare:

```python
# BAD: hides typos, TypeErrors, and real bugs!
try:
    save_task(data)
except Exception:
    pass
```

```python
# GOOD: catches only the expected failure and handles it deliberately
try:
    conn.execute("INSERT INTO users (email) VALUES (?)", (email,))
except sqlite3.IntegrityError:
    raise ConflictError("Email already registered.")
```

A bare `except:` or `except Exception: pass` **swallows** bugs and makes debugging a nightmare.

---

## Where This Shows Up

In `debugging/01-swallowed-exceptions/`, a broad `except Exception:` hides a real failure and causes silent data loss.

---

## Try It

Look at `examples/02-handling-exceptions/main.py` and notice how `ValueError` and `FileNotFoundError` are handled separately.

---

## What You Need to Understand

- Use `try` / `except <SpecificError>` / `else` / `finally` / `raise`.
- Catch only specific exceptions you know how to handle; never silently swallow `Exception`.

---

## Checkpoint

1. What is the difference between the `else` and `finally` blocks in a `try` statement?
2. Why is `except Exception: pass` dangerous?
