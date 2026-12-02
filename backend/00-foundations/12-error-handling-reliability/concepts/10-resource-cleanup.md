# Resource Cleanup

*`00-foundations/12-error-handling-reliability/concepts/10-resource-cleanup.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When a function opens a file or database connection and raises an exception halfway through, what happens to that open resource?

---

## Why Resources Leak

If you write:

```python
file = open("tasks.json", "r")
data = json.loads(file.read())  # What if this raises JSONDecodeError?
file.close()                    # Never reached!
```

When an exception occurs on line 2, `file.close()` is skipped. Over time, leaked file handles, database connections, or network sockets exhaust system limits or lock files.

---

## Context Managers (`with`) and `try/finally`

Python's `with` statement guarantees cleanup **even when an exception is raised**:

```python
with open("tasks.json", "r") as file:
    data = json.loads(file.read())
# file is ALWAYS closed here, whether json.loads succeeded or failed
```

For resources without a `with` context manager, `try ... finally:` gives the same guarantee:

```python
conn = sqlite3.connect("app.db")
try:
    run_queries(conn)
finally:
    conn.close()
```

---

## Where This Shows Up

In `examples/06-resource-cleanup/main.py`, a simulated failure occurs while reading a file, and the `with` block still closes the file cleanly.

---

## Try It

Look at `debugging/05-resource-not-released/` and see how an unclosed resource causes subsequent operations to fail.

---

## What You Need to Understand

- Open files, database connections, and network sockets must always be closed—even on error paths.
- Use `with` context managers (or `try...finally`) so cleanup never gets skipped.

---

## Checkpoint

1. Why is `file = open(...); ...; file.close()` unsafe when exceptions can occur?
2. How does `with open(...) as f:` guarantee the file is closed?
