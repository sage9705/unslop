# Exercise: Create a Repository

*`00-foundations/04-git/exercises/01-create-a-repository/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Create a git repository for a new shop project from scratch. Nothing is tracked yet. You need to initialize the repository, configure your identity, add a `.gitignore`, and make the first commit.

## What You Need to Build

In a new folder:

1. Create `README.md` describing the shop project.
2. Create `shop.py` with a single function `total(items)` that sums prices.
3. Run `git init`.
4. Configure `user.name` and `user.email`.
5. Create `.gitignore` excluding `__pycache__/` and `.env`.
6. Stage all three files and commit with a clear message.

## Concepts You'll Need

- [`01-starting-a-project.md`](../../workflow/01-starting-a-project.md)
- [`05-staging-area.md`](../../concepts/05-staging-area.md)
- [`13-gitignore.md`](../../concepts/13-gitignore.md)

## Self Check

```bash
git status
git log --oneline
```

`git status` should report a clean working tree. `git log --oneline` should show one commit.

## Verify

Run from inside the folder:

```bash
git status
git log --oneline
cat .gitignore
```

You should see a clean status, one commit, and the ignore rules you wrote.
