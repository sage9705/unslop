# Exercise: Track Changes

*`00-foundations/04-git/exercises/02-track-changes/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

You have a repository with one committed file. Make changes and track them through the git workflow: edit, inspect the diff, stage, commit, and verify.

## What You Need to Build

Starting from your repository in `exercises/01-create-a-repository/`:

1. Edit `shop.py` to add a `discount(price, percent)` function.
2. Run `git diff` to see the unstaged changes.
3. Stage `shop.py` with `git add`.
4. Run `git diff --staged` to see the staged changes.
5. Commit with a clear message.
6. Run `git status` and `git log --oneline` to verify.

## Concepts You'll Need

- [`04-changes-and-diffs.md`](../../concepts/04-changes-and-diffs.md)
- [`05-staging-area.md`](../../concepts/05-staging-area.md)
- [`06-commits.md`](../../concepts/06-commits.md)

## Self Check

```bash
git status
git log --oneline
```

`git status` should be clean. `git log --oneline` should show two commits.

## Verify

Run from inside the folder:

```bash
git status
git log --oneline
git show HEAD
```

You should see a clean tree, two commits, and the discount function in the latest commit's diff.
