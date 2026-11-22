# Tool Guide: Coverage Tools

*`00-foundations/11-testing/tools/05-coverage-tools.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Measuring Coverage with `coverage.py`

Install `coverage` and run your `unittest` suite under it:

```bash
pip install coverage
coverage run -m unittest discover -s tests
coverage report -m
```

The `-m` flag shows the exact **Missing** line numbers for each file—useful for spotting branches you forgot to test (such as error handlers).

For branch coverage:

```bash
coverage run --branch -m unittest discover -s tests
coverage report -m
```

---

## Remember

Coverage shows **what ran**, not **whether your assertions are meaningful**. Treat missed lines as clues to inspect, not a percentage target to game.
