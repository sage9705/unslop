# Debugging 05: Unclear Responsibilities

*`00-foundations/10-application-architecture/debugging/05-unclear-responsibilities/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"A developer created `helpers.py` to 'clean up' the app, and now nobody knows where anything lives—`helpers.py` has SQL queries, email checks, HTTP status formatting, and task priority rules all in one file!"

## Reproduce It

Inspect [`helpers.py`](./helpers.py) and run:

```bash
python -c "import helpers; print(dir(helpers))"
```

## Expected Behavior

Each module should have high cohesion and one clear responsibility:
- Validation checks in `validation.py`
- Task business rules in `services.py`
- SQLite queries in `data_access.py`
- HTTP response formatting in `responses.py`

## Investigate

1. List every function in `helpers.py` and label its actual responsibility.
2. Split `helpers.py` into cohesive, clearly named modules with one-way dependencies.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Group functions by what they change for: `is_valid_email` -> `validation.py`; `fetch_tasks` -> `data_access.py`; `create_task_record` -> `services.py`; `json_response` -> `responses.py`.

</details>

## Self Check

Delete or empty `helpers.py`, and confirm every caller imports from the new cohesive module matching that responsibility.
