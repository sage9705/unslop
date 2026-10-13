# Making Small Commits

*`00-foundations/04-git/workflow/02-making-small-commits.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Workflow**

## The Question

You changed five things. Should they be one commit or five? How small should a commit be?

---

## One Logical Change Per Commit

Each commit should contain exactly one logical change: one bug fix, one feature, one refactor, one documentation update. If you cannot describe the commit in a single sentence without using "and," it is probably two commits.

Small commits are easier to review, easier to revert, and easier to understand six months from now.

---

## Use the Staging Area

Stage only the files belonging to one logical change, then commit. Repeat for each change. This is why the staging area exists.

```
1. Fix pricing bug -> stage pricing.py -> commit
2. Add discount feature -> stage discount.py -> commit
3. Update docs -> stage README.md -> commit
```

---

## Write Good Messages

Subject line under 50 characters, present tense, imperative mood: "Fix pricing bug," not "Fixed pricing bug." Body explains why. The diff shows what; the message explains why.

---

## Do Not Commit Half-Finished Work

A commit should leave the project in a working state, or at least a state you can return to. Do not commit broken code just to save progress. Use a branch if you need to save work-in-progress without touching `main`.

---

## Where This Fits

Small commits make merge conflicts smaller and easier to resolve. They make `git bisect` (finding the commit that introduced a bug) precise. They make your history a useful document instead of a list of "fix" and "stuff" commits.

---

## Try It

Make three unrelated changes to three different files. Stage and commit each one separately with its own message. Run `git log --oneline` to see three distinct commits.

---

## What You Should Be Able to Do

- separate your work into logical commits
- use `git add` to stage one change at a time
- write commit messages with a subject line and a why-focused body
- keep each commit in a state the project can return to

---

## Exercise

On your shop project, make two changes: fix a bug in one file and add a feature in another. Commit them separately, each with a clear message. Verify there are two commits in `git log --oneline`.

---

## Checkpoint

Explain, in your own words:

1. What does "one logical change per commit" mean?
2. How does the staging area help you make small commits?
3. Why should a commit leave the project in a returnable state?
