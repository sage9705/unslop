# Merge Conflicts

*`00-foundations/04-git/concepts/10-merge-conflicts.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You merge a branch and git says "automatic merge failed; fix conflicts and then commit the result." What does that mean, and what do you do?

---

## What a Conflict Is

A **merge conflict** happens when both branches changed the same lines of the same file, and git cannot decide which version to keep. Git does not guess. It stops the merge, marks the conflicted file, and waits for you to resolve it.

Conflicts are not errors. They are git asking you to make a decision it cannot make on its own.

---

## Conflict Markers

When a file has a conflict, git rewrites it with conflict markers:

```
<<<<<<< HEAD
return price * 0.9
=======
return price * 0.95
>>>>>>> feature-discount
```

- `<<<<<<< HEAD` marks the start of the version on the branch you are on (usually `main`).
- `=======` separates the two versions.
- `>>>>>>> feature-discount` marks the end of the version from the branch being merged.

Your job is to edit the file, choose the correct version (or write a new one), remove all conflict markers, and save.

---

## Resolving a Conflict

1. Open the conflicted file.
2. Decide what the correct content should be.
3. Edit the file to remove all conflict markers and leave the resolved content.
4. Run `git add <file>` to stage the resolution.
5. Run `git commit` to complete the merge.

Until you stage and commit, git considers the merge in progress. `git status` shows "Unmerged paths."

---

## Aborting a Merge

If you get in over your head, `git merge --abort` cancels the merge and returns everything to how it was before you started. Use it when you need to start over.

---

## Where This Shows Up

Conflicts happen on teams when two people edit the same function. They happen alone when you edit the same line on `main` and on a feature branch. They are normal, expected, and resolvable. The key is not to panic: the conflict markers show you exactly what the two versions are, and you decide.

---

## Try It

Create a repository with one file committed on `main`. Create a branch, edit line 5 differently on both branches, commit on both, then merge. Resolve the conflict by choosing one version, stage the file, and commit.

---

## What You Need to Understand

- a conflict means both branches changed the same lines of the same file
- git marks conflicts with `<<<<<<<`, `=======`, and `>>>>>>>`
- you resolve by editing the file, removing markers, staging with `git add`, and committing
- `git merge --abort` cancels an in-progress merge

---

## Exercise

Initialize a repository with one file. Edit the same line on `main` and on a branch. Commit both. Attempt the merge and resolve the conflict. Confirm `git status` is clean afterward.

---

## Checkpoint

Explain, in your own words:

1. What causes a merge conflict?
2. What do the conflict markers `<<<<<<<`, `=======`, and `>>>>>>>` mean?
3. What are the steps to resolve a conflict and complete the merge?
