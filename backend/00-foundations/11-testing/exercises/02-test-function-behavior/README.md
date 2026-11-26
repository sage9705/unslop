# Exercise 02: Test Function Behavior

*`00-foundations/11-testing/exercises/02-test-function-behavior/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Test both normal inputs and unexpected inputs on a pure Python function.

## What You Need to Build

Write tests for a `paginate(items, limit, offset)` function covering:
1. Normal slice (`limit=2, offset=2` on 5 items).
2. `offset` past the end of the list (returns `[]`).
3. Empty `items` list.
4. Negative `limit` or `offset` (assert it raises `ValueError` using `assertRaises`).
