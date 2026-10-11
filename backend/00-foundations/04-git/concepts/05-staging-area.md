# Staging Area

*`00-foundations/04-git/concepts/05-staging-area.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You changed three files. You only want to commit two of them. How do you choose?

---

## What the Staging Area Does

The **staging area**, also called the index, is a middle ground between your working directory and the repository. It holds the changes you intend to include in the next commit, and nothing else.

Without staging, every `git commit` would have to include every change you have made. You could not split your work into focused commits. The staging area lets you prepare a commit deliberately, one change at a time.

---

## Staging and Unstaging

`git add <file>` copies the current version of a file from the working directory into the staging area. The file is now staged. If you edit it again after staging, the working directory differs from the staging area, and you must `git add` it again to stage the new version.

`git restore --staged <file>` removes a file from the staging area without touching your working directory. The changes stay in your file; they just will not be part of the next commit.

---

## Why Staging Matters

Imagine you fixed a bug in `pricing.py` and added a new feature in `catalog.py` at the same time. These are two logical changes. With staging, you commit `pricing.py` first with a message about the bug fix, then commit `catalog.py` with a message about the feature. Without staging, they would be mixed into one commit, and reverting the bug fix later would also undo the feature.

---

## The Commit Captures the Staging Area

When you run `git commit`, git records exactly what is in the staging area at that moment. Changes you made but did not stage stay in the working directory, uncommitted, waiting for a future commit.

---

## Where This Shows Up

Staging is how you make small, meaningful commits. It is also how you avoid committing secrets, debug output, or half-finished experiments. You stage only what belongs, then commit.

---

## Try It

Edit two files. Stage only the first one with `git add`. Run `git status`. The first file appears under "Changes to be committed." The second appears under "Changes not staged for commit." Commit the staged file. The second file remains modified and uncommitted.

---

## What You Need to Understand

- the staging area holds changes prepared for the next commit
- `git add` copies a file from the working directory into the staging area
- `git restore --staged` removes a file from staging without changing the working directory
- `git commit` records only what is staged, not everything you changed

---

## Exercise

Initialize a repository with one committed file. Create two new files. Stage only one of them. Commit. Run `git status` and confirm the other file is still untracked and uncommitted.

---

## Checkpoint

Explain, in your own words:

1. What is the staging area, and what does it sit between?
2. What happens when you edit a file after staging it?
3. What does `git commit` record: everything you changed, or only what is staged?
