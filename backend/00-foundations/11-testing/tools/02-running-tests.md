# Tool Guide: Running Tests

*`00-foundations/11-testing/tools/02-running-tests.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Running Tests from the Terminal

Run all discovered tests in the current folder:

```bash
python -m unittest
```

Run with verbose output (prints each test name and pass/fail status):

```bash
python -m unittest -v
```

Run a specific file, class, or single test method:

```bash
python -m unittest test_validation.py
python -m unittest test_validation.TestValidation.test_empty_title
```

---

## Reading Output

- `.` (dot): test passed.
- `F`: **Failure** — an assertion failed (`AssertionError`).
- `E`: **Error** — an unexpected exception crashed the test (e.g., `KeyError`, `ZeroDivisionError`).
- `OK`: every test passed.
- `FAILED (failures=1)`: one assertion failed; read the traceback to see which line and what `actual != expected` values differed.
