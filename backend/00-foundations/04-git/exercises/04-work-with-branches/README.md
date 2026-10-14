# Exercise: Work with Branches

*`00-foundations/04-git/exercises/04-work-with-branches/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice the full branch lifecycle: create a branch, commit on it, switch to `main`, make an unrelated change, merge the branch, and delete it.

## What You Need to Build

Starting from your repository:

1. Create a branch `add-tax`.
2. Switch to `add-tax` and add a tax calculation function. Commit.
3. Switch back to `main`.
4. Fix a typo in `README.md` on `main`. Commit.
5. Merge `add-tax` into `main`.
6. Delete `add-tax`.

## Concepts You'll Need

- [`03-working-with-branches.md`](../../workflow/03-working-with-branches.md)
- [`08-branches.md`](../../concepts/08-branches.md)
- [`09-merging.md`](../../concepts/09-merging.md)

## Self Check

```bash
git branch
git log --oneline --graph
```

`git branch` should not list `add-tax`. `git log --oneline --graph` should show the branch and merge.

## Verify

Run from inside the folder:

```bash
git branch
git log --oneline --graph
git status
```

You should see no `add-tax` branch, a graph showing the merge, and a clean status.
