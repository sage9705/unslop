# Debugging: Wrong Branch

*`00-foundations/04-git/debugging/02-wrong-branch/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I committed my feature, but it is on `main` instead of the feature branch. Now `main` has half-finished code and I cannot tell what was supposed to be stable."

## Reproduce It

```bash
git branch
git log --oneline
```

Confirm you are on `main` and the feature commit is on `main`.

## Investigate

Find the commit ID of the feature work with `git log --oneline`. Note where `main` points and where the feature branch should point.

## Fix It

If the feature commit has not been pushed:

1. Create the feature branch at the current commit: `git branch add-feature`.
2. Reset `main` back to the commit before the feature: `git reset --hard HEAD~1`.
3. Switch to `add-feature` to continue working there.

If the commit has already been pushed, do not reset history. Instead, revert the commit on `main` and redo the work on a branch.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`git branch <name>` creates a pointer at the current commit without switching. `git reset --hard` moves the branch pointer and discards uncommitted changes. Only reset local, unpushed commits.

</details>

## Self Check

```bash
git branch
git log --oneline
```

`main` should be back to its pre-feature commit. `add-feature` should hold the feature work.
