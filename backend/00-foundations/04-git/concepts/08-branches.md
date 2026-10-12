# Branches

*`00-foundations/04-git/concepts/08-branches.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You want to try a new feature without risking the working code. How do you work on both at the same time?

---

## What a Branch Is

A **branch** is a lightweight pointer to a commit. It is not a copy of your files. It is a name, like `main` or `feature-discount`, that points to one commit in the history chain. Creating a branch takes almost no time and almost no space because it is just a name and a commit ID.

When you make a commit on a branch, the branch pointer moves forward to the new commit. Other branches do not move.

---

## The Default Branch

The first branch in a repository is usually called `main` (older repositories may call it `master`). It points to the latest commit on the primary line of development. You create new branches from `main` to do work, then merge them back when finished.

---

## Switching Branches

`git checkout <branch>` or `git switch <branch>` moves your working directory to match the branch's commit. Git replaces your files with the versions stored in that commit. Any uncommitted changes in your working directory come with you, unless they conflict with the branch you are switching to.

---

## Creating a Branch

`git branch <name>` creates a new branch pointing to your current commit. It does not switch you to it. `git checkout -b <name>` or `git switch -c <name>` creates and switches in one step.

---

## Branches Are Cheap

Because a branch is just a pointer, you can create ten branches for ten ideas and keep them all indefinitely. You do not need to delete a branch after merging. You can keep it as a record of what was tried.

---

## Deleting a Branch

`git branch -d <name>` deletes a branch that has been merged into its parent. Git prevents you from deleting a branch with unmerged commits unless you force it with `-D`. Deleting a branch removes the pointer, not the commits. The commits remain until git's garbage collection removes unreferenced objects.

---

## Where This Shows Up

You are working on `main`. A customer reports a bug. You create a branch `fix-checkout-bug`, switch to it, fix the bug, and commit. `main` still has the bug, but your branch has the fix. You test the branch, then merge it into `main`. Meanwhile, `main` kept working for everyone else.

---

## Try It

Create a repository with one commit on `main`. Create a branch `experiment`. Switch to it. Make a commit. Switch back to `main`. Confirm the experiment commit does not appear in `git log` on `main`.

---

## What You Need to Understand

- a branch is a pointer to a commit, not a copy of files
- the default branch is usually `main`
- `git checkout` or `git switch` moves your working directory to a branch's commit
- `git branch <name>` creates a branch; `git checkout -b <name>` creates and switches
- branches are cheap; create one for each line of work

---

## Exercise

Initialize a repository. Create and commit a file on `main`. Create a branch `feature`. Switch to `feature`. Create and commit a different file. Switch back to `main`. Confirm the feature file is not visible on `main`.

---

## Checkpoint

Explain, in your own words:

1. What is a branch, and what does it point to?
2. What happens to other branches when you commit on one branch?
3. What is the difference between `git branch <name>` and `git checkout -b <name>`?
