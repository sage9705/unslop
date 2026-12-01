# Errors and Exceptions

*`00-foundations/12-error-handling-reliability/concepts/02-errors-and-exceptions.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What is the difference between a bug that produces the wrong answer and an exception raised by Python?

---

## Logic Errors vs. Runtime Exceptions

Compare two snippets:

```python
# Raises a runtime exception
result = 10 / 0  # ZeroDivisionError: division by zero
```

```python
# Runs without raising an exception, but produces the wrong result if you meant addition
result = 10 - 5  # 5 instead of 15
```

An **exception** is Python's signal that an operation could not continue normally (e.g., `ZeroDivisionError`, `ValueError`, `KeyError`, `FileNotFoundError`, `sqlite3.IntegrityError`).

When an exception is not caught, Python prints a **traceback** showing:
1. The call stack (which function called which).
2. The exact file and line number where it occurred.
3. The exception type and message.

---

## Where This Shows Up

In `examples/02-handling-exceptions/main.py`, you will see how different exception types (`ValueError`, `KeyError`, `FileNotFoundError`) carry specific meanings.

---

## Try It

Run `python -c "int('abc')"` in your terminal and read the three parts of the traceback (call stack, line, exception type/message).

---

## What You Need to Understand

- An exception is a runtime signal that execution cannot continue normally.
- A logic error can still run without raising any exception.
- Reading a traceback from bottom to top tells you the exact exception type, message, and call chain.

---

## Checkpoint

1. What is the difference between a logic error and a runtime exception?
2. What three pieces of information does a Python traceback give you?
