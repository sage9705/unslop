# Structuring a Test

*`00-foundations/11-testing/concepts/05-structuring-a-test.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How do you write a test so another developer can read it and understand what is being tested in five seconds?

---

## Arrange, Act, Assert (AAA)

Most well-written tests follow a simple three-part structure:

1. **Arrange:** Set up the inputs, objects, or database state needed for the test.
2. **Act:** Call the function or endpoint being tested.
3. **Assert:** Check that the result (or error) matches expectations.

```python
def test_add_two_numbers(self):
    # Arrange
    first = 5
    second = 3

    # Act
    result = add(first, second)

    # Assert
    self.assertEqual(result, 8)
```

---

## Why AAA Helps

- It keeps setup separated from the action being tested.
- It makes it obvious *which* single behavior the test is checking.
- If a test has 5 Act-Assert pairs interleaved together, splitting them into separate AAA tests makes failures much easier to pinpoint.

---

## Naming Tests Clearly

Name each test after the behavior and condition it checks:
- `test_create_task_with_valid_title_returns_task`
- `test_create_task_with_empty_title_returns_error`

When a test fails, its name alone tells you what broke.

---

## Where This Shows Up

Every test in `examples/` follows the Arrange–Act–Assert pattern.

---

## Try It

Identify the Arrange, Act, and Assert sections in `examples/03-testing-business-logic/test_tasks.py`.

---

## What You Need to Understand

- Structure tests into **Arrange**, **Act**, and **Assert**.
- Test one clear behavior per test method and give it a descriptive name.

---

## Checkpoint

1. What does each step in Arrange, Act, Assert do?
2. Why is `test_create_task_rejects_empty_title` a better name than `test_task_2`?
