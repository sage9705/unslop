# Exercise: Create Meaningful Commits

*`00-foundations/04-git/exercises/03-create-meaningful-commits/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice making small, focused commits. Each commit should contain one logical change with a clear message explaining what and why.

## What You Need to Build

Starting from your repository:

1. Make a bug fix in one file. Commit it alone with a message like "Fix checkout total."
2. Make a new feature in another file. Commit it alone with a message like "Add discount function."
3. Update documentation in a third file. Commit it alone with a message like "Update README with usage."

Each commit should touch exactly one file and one logical change.

## Concepts You'll Need

- [`02-making-small-commits.md`](../../workflow/02-making-small-commits.md)
- [`05-staging-area.md`](../../concepts/05-staging-area.md)
- [`06-commits.md`](../../concepts/06-commits.md)

## Self Check

```bash
git log --oneline
```

You should see three commits, each with a short subject line and no vague messages like "fix" or "stuff."

## Verify

Run from inside the folder:

```bash
git log --oneline
git show --stat HEAD~2
git show --stat HEAD~1
git show --stat HEAD
```

Each commit should show exactly one file changed.
