# Recovering from Mistakes

*`00-foundations/04-git/workflow/05-recovering-from-mistakes.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Workflow**

## The Question

You made a mistake. A bad commit, a file you did not mean to change, a branch you should not have merged. How do you undo it without making things worse?

---

## Uncommitted Changes: git restore

You edited a file but have not committed. You want it back to how it was in the last commit:

```bash
git restore <file>
```

This replaces the working directory file with the committed version. Your edits are gone. Use it only when you are sure you do not need them.

## Unstaging: git restore --staged

You staged a file with `git add` but have not committed. You want to unstage it without losing your edits:

```bash
git restore --staged <file>
```

The file stays modified in the working directory. It just will not be part of the next commit.

## A Bad Commit: git revert

You committed something you should not have. You want to undo it without rewriting history:

```bash
git revert <commit-id>
```

This creates a new commit that does the opposite of the bad commit. History stays intact. This is the safe choice on shared branches like `main`.

## Amend the Last Commit: git commit --amend

You just committed and realize you forgot a file or wrote a bad message:

```bash
git add <forgotten-file>
git commit --amend
```

This replaces the last commit with a new one that includes the staged changes and a new message. Only amend commits you have not pushed.

## Reset with Care

`git reset` moves the branch pointer backward. `--soft` keeps your changes staged. `--mixed` keeps them unstaged. `--hard` discards them completely. `--hard` destroys work. Use it only on local, unpushed commits.

## Where This Fits

Mistakes are normal. Git's recovery commands exist because everyone makes them. The key is knowing which tool matches the mistake: `restore` for uncommitted changes, `revert` for shared history, `amend` for your last local commit.

---

## Try It

Make a commit. Then amend it to add a forgotten file. Then revert a commit on a separate branch. Confirm `git log` shows both the original and the undo.

---

## What You Should Be Able to Do

- restore an uncommitted file to its last committed state
- unstage a file without losing changes
- revert a commit by creating an opposite commit
- amend your last local commit
- understand that `--hard` discard destroys work

---

## Exercise

On your repository, make a commit with a typo in the message. Amend the commit to fix the message. Then make a second commit and revert it. Confirm the history is coherent.

---

## Checkpoint

Explain, in your own words:

1. What is the difference between `git restore` and `git restore --staged`?
2. When should you use `git revert` instead of `git reset`?
3. What does `git commit --amend` do, and when should you avoid using it?
