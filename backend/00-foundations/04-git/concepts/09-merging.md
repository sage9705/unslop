# Merging

*`00-foundations/04-git/concepts/09-merging.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You finished a feature on a branch. How do you bring it back into `main`?

---

## What a Merge Does

A **merge** combines the work from one branch into another. It finds the common ancestor: the commit where the two branches diverged. It integrates all changes from both sides since then.

You merge a feature branch into `main` while standing on `main`:

```bash
git checkout main
git merge feature-discount
```

After the merge, `main` contains everything from both branches.

---

## Fast-Forward Merge

If `main` has not moved since you created the feature branch, git can simply slide the `main` pointer forward to the feature branch's latest commit. This is a **fast-forward merge**. No new commit is created, and no merge commit message is needed.

```
main:     A --- B
            \
             C --- D  (feature)
                  ^
            main now points to D
```

---

## Merge Commit

If `main` has new commits since you created the feature branch, git cannot fast-forward. It creates a **merge commit** with two parents: the latest commit on `main` and the latest commit on the feature branch. This merge commit ties the two histories together.

```
main:     A --- B --- E  (merge commit)
            \       /
             C --- D   (feature)
```

The merge commit E has parents B and D. It represents the point where the two lines of work rejoined.

---

## Where This Shows Up

Merge is how collaboration happens. One developer works on authentication on one branch, another works on the product catalog on another. Each merges into `main` when ready. The merge commit preserves the fact that two separate lines of work were combined.

---

## Try It

Create a repository with one commit on `main`. Create a branch, make a commit, and merge it into `main`. This is a fast-forward. Then make a new commit on `main`, switch to the branch, make a different commit, and merge again. This creates a merge commit.

---

## What You Need to Understand

- merging combines work from one branch into another
- a fast-forward merge happens when the target branch has not moved; no new commit is created
- a merge commit is created when both branches have new commits; it has two parents
- you merge while standing on the branch you want to update

---

## Exercise

Initialize a repository with one commit on `main`. Create a branch and commit on it. Merge the branch into `main` (fast-forward). Then commit on `main`, commit on the branch, and merge again (merge commit). Run `git log --oneline --graph` to see both merge types.

---

## Checkpoint

Explain, in your own words:

1. What does a merge do, and what command do you run to perform one?
2. What is a fast-forward merge, and when does it happen?
3. What is a merge commit, and how many parents does it have?
