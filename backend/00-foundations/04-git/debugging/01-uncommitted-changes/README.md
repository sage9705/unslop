# Debugging: Uncommitted Changes

*`00-foundations/04-git/debugging/01-uncommitted-changes/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I edited `pricing.py` this morning to test something. Now I cannot remember what I changed, and I want it back to how it was committed. Running `git status` shows the file as modified."

## Reproduce It

```bash
git status
```

The file `pricing.py` appears under "Changes not staged for commit."

## Investigate

Run `git diff pricing.py` to see exactly what changed. Decide whether you want to keep the change or throw it away.

## Fix It

To discard the uncommitted edits and return the file to its last committed state:

```bash
git restore pricing.py
```

Confirm with `git status` that the working tree is clean.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`git restore` replaces the working directory file with the committed version. It does not touch committed history. If you already staged the change, use `git restore --staged pricing.py` first, then `git restore pricing.py`.

</details>

## Self Check

```bash
git status
git diff pricing.py
```

`git status` should report nothing to commit. `git diff` should show no changes.
