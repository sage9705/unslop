# Changes and Diffs

*`00-foundations/04-git/concepts/04-changes-and-diffs.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You edited a file. What does git see? How do you look at exactly what changed before you commit it?

---

## What Git Sees

After you edit a file in the working directory, git compares it to the last committed version. The file is now **modified**. Git does not automatically track that change. It sits in the working directory, unstaged, waiting for you to decide whether it belongs in the next commit.

You can see which files are modified with `git status`. Git divides them into two groups: staged (marked with `git add`) and unstaged (changed but not staged).

---

## Looking at a Diff

A **diff** is a line-by-line comparison between two versions of a file. Lines you removed are marked with `-`. Lines you added are marked with `+`. Lines that did not change appear as context.

Run `git diff` to see unstaged changes: what you have edited but not yet staged. Run `git diff --staged` to see staged changes: what you have marked with `git add` but not yet committed.

---

## Reading a Diff

```
diff --git a/pricing.py b/pricing.py
index a1b2c3d..e4f5g6h 100644
--- a/pricing.py
+++ b/pricing.py
@@ -10,5 +10,6 @@ def calculate_total(items):
     total = 0
     for item in items:
-        total += item.price
+        total += item.price * item.quantity
+    total += tax
     return total
```

This diff shows one line removed (`total += item.price`) and two lines added (the corrected calculation plus a tax line). Everything else is context, shown so you know where the change fits.

---

## Diffs Are Not Stored

Remember: git stores snapshots, not diffs. The diff you see with `git diff` is computed on the fly by comparing two snapshots. Git does not need to store the diff because it already has both complete snapshots in the repository.

---

## Where This Shows Up

Before every commit, review `git diff`. It catches mistakes: a debug print left in, a variable renamed in one place but not another, a file you meant to delete but only emptied. The diff is your last chance to see what you are about to record forever.

---

## Try It

Edit a committed file. Run `git status` to see it listed as modified. Run `git diff` to see the exact line changes. Stage the file with `git add`. Run `git diff` again. It will show nothing for unstaged changes. Run `git diff --staged` to see what is queued for the next commit.

---

## What You Need to Understand

- a modified file is changed in the working directory but not yet committed
- `git diff` shows unstaged changes; `git diff --staged` shows staged changes
- `-` marks removed lines, `+` marks added lines
- git computes diffs by comparing snapshots; it does not store diffs

---

## Exercise

Initialize a repository with one committed file. Edit the file, changing at least three lines. Run `git diff` to see the changes. Stage the file, then run `git diff --staged`. Confirm both show the same changes at different stages.

---

## Checkpoint

Explain, in your own words:

1. What does `git status` tell you about modified files?
2. What is the difference between `git diff` and `git diff --staged`?
3. What do the `-` and `+` markers mean in a diff?
