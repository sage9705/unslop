# Commit History

*`00-foundations/04-git/examples/02-commit-history/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates viewing and inspecting commit history: `git log`, `git log --oneline`, `git show`, and `git diff` between commits.

## Concepts It Demonstrates

- [`06-commits.md`](../../concepts/06-commits.md), what a commit stores
- [`07-git-history.md`](../../concepts/07-git-history.md), viewing history with git log

## How to Run

```bash
git log
git log --oneline
git show a1b2c3d
git diff e3f4g5h a1b2c3d
```

## Sample Output

```
commit a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0
Author: Shop Owner <owner@example.com>
Date:   Mon Nov 9 10:00:00 2026 +0000

    Add tax to checkout total

    Orders in California need 7.25 percent sales tax.

diff --git a/pricing.py b/pricing.py
index old..new 100644
--- a/pricing.py
+++ b/pricing.py
@@ -5,3 +5,4 @@ def total(items):
     s = 0
     for i in items:
         s += i.price
+    s *= 1.0725
     return s
```

## Try Changing

- Make a new commit and watch it appear at the top of `git log`.
- Use `git show` on an older commit to see what it changed.
- Use `git diff` between two commits to see all changes across both.
