# Working with Branches

*`00-foundations/04-git/workflow/03-working-with-branches.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Workflow**

## The Question

You want to try a new idea without breaking `main`. How do you branch, work, and come back?

---

## Create a Branch for Each Idea

Never experiment directly on `main`. Create a branch for every feature, bug fix, or experiment. Name it for what it does: `add-discount`, `fix-checkout-total`, `try-new-catalog-format`.

```bash
git checkout -b add-discount
```

This creates the branch and switches to it in one step.

## Work and Commit on the Branch

Make your changes and commit them as usual. `main` stays untouched while you work. You can make as many commits on the branch as you need.

## Switch Back to main

When you are done, switch back to `main`:

```bash
git checkout main
```

Your branch's changes are not on `main` yet. They live only on the branch until you merge.

## Merge the Branch Into main

Stand on `main` and merge the branch:

```bash
git merge add-discount
```

If `main` has not moved, this is a fast-forward. If it has, git creates a merge commit. Resolve any conflicts before completing the merge.

## Delete the Branch When Done

After merging, the branch has served its purpose:

```bash
git branch -d add-discount
```

Git refuses to delete a branch with unmerged commits unless you force it with `-D`.

## Where This Fits

Branches make it safe to try things. If an experiment fails, you abandon the branch and `main` never knew it existed. If it succeeds, you merge it in. Your main line of development always stays working.

---

## Try It

On your repository, create a branch `experiment`, make a commit, switch to `main`, confirm the experiment is not there, then merge the branch into `main` and delete it.

---

## What You Should Be Able to Do

- create and switch to a new branch
- commit changes on a branch without affecting `main`
- merge a branch back into `main`
- delete a merged branch

---

## Exercise

On your shop project, create a branch `add-search`, add a search function, commit, switch to `main`, merge `add-search` into `main`, and delete the branch. Verify `git branch` no longer lists `add-search`.

---

## Checkpoint

Explain, in your own words:

1. Why not experiment directly on `main`?
2. What command creates a branch and switches to it in one step?
3. What happens when you delete a branch that has unmerged commits?
