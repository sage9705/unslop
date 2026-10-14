# Debugging: Merge Conflict

*`00-foundations/04-git/debugging/03-merge-conflict/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to merge my feature branch into `main`, and git said automatic merge failed. Now `pricing.py` has weird markers in it and `git status` says unmerged paths."

## Reproduce It

```bash
git status
cat pricing.py
```

The file contains `<<<<<<< HEAD`, `=======`, and `>>>>>>>` markers.

## Investigate

Read the conflict markers. The section between `<<<<<<< HEAD` and `=======` is the version on your current branch. The section between `=======` and `>>>>>>>` is the version from the branch being merged.

## Fix It

1. Edit `pricing.py` to choose the correct version (or combine both).
2. Remove all conflict markers.
3. Save the file.
4. Stage the resolution: `git add pricing.py`.
5. Complete the merge: `git commit`.

Until you commit, the merge remains in progress.

<details>
<summary>Hint, if you're genuinely stuck</summary>

If you want to abandon the merge entirely, run `git merge --abort`. This returns everything to how it was before you started the merge.

</details>

## Self Check

```bash
git status
cat pricing.py
```

`git status` should report a clean tree. `pricing.py` should contain no conflict markers.
