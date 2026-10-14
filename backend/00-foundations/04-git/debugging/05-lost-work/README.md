# Debugging: Lost Work

*`00-foundations/04-git/debugging/05-lost-work/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I reset my branch and now my commits are gone. I did not push them. Can I get them back?"

## Reproduce It

```bash
git log --oneline
```

The commits you expect are not in the current branch history.

## Investigate

Git keeps a record of every move the branch pointer made in the **reflog**:

```bash
git reflog
```

Look for the commit ID before the reset. The reflog shows `checkout`, `commit`, `reset`, and `merge` actions, each with a commit ID.

## Fix It

Find the lost commit ID in the reflog. Create a branch at that commit:

```bash
git branch recover-work <commit-id>
```

Switch to `recover-work` and your work is back. You can then merge or cherry-pick it where it belongs.

<details>
<summary>Hint, if you're genuinely stuck</summary>

The reflog is local and keeps entries for 90 days by default. It is your safety net when you rewrite history by mistake. Use it before panicking.

</details>

## Self Check

```bash
git reflog
git branch
```

The reflog should show the lost commit. A branch at that commit should restore the work.
