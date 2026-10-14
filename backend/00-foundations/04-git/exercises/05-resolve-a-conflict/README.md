# Exercise: Resolve a Conflict

*`00-foundations/04-git/exercises/05-resolve-a-conflict/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice creating and resolving a merge conflict by editing the same line on two branches.

## What You Need to Build

Starting from your repository:

1. On `main`, edit `pricing.py` line 5 to `return price * 1.05`. Commit.
2. Create a branch `feature-discount`.
3. On `feature-discount`, edit `pricing.py` line 5 to `return price * 0.90`. Commit.
4. Switch to `main`.
5. Merge `feature-discount` into `main`. It will conflict.
6. Edit `pricing.py` to resolve the conflict, keeping the version you choose.
7. Stage and commit the resolution.

## Concepts You'll Need

- [`10-merge-conflicts.md`](../../concepts/10-merge-conflicts.md)
- [`09-merging.md`](../../concepts/09-merging.md)

## Self Check

```bash
git status
git log --oneline
```

`git status` should be clean after resolving. `git log --oneline` should show the merge commit.

## Verify

Run from inside the folder:

```bash
git status
git log --oneline --graph
cat pricing.py
```

You should see a clean tree, a merge commit in the graph, and `pricing.py` with no conflict markers.
