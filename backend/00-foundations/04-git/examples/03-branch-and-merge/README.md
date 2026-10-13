# Branch and Merge

*`00-foundations/04-git/examples/03-branch-and-merge/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates creating a branch, committing on it, switching back to `main`, merging the branch, and deleting it. Shows both a fast-forward merge and a merge commit.

## Concepts It Demonstrates

- [`08-branches.md`](../../concepts/08-branches.md), branches as pointers to commits
- [`09-merging.md`](../../concepts/09-merging.md), fast-forward and merge commits

## How to Run

```bash
git checkout -b add-discount
echo "discount logic" >> pricing.py
git add pricing.py
git commit -m "Add discount feature"
git checkout main
git merge add-discount
git branch -d add-discount
```

## Sample Output

```
Switched to a new branch 'add-discount'
[add-discount a1b2c3d] Add discount feature
 1 file changed, 1 insertion(+)
Switched to branch 'main'
Updating a1b2c3d..e3f4g5h
Fast-forward
 1 file changed, 1 insertion(+)
Deleted branch add-discount (was e3f4g5h).
```

## Try Changing

- Make a commit on `main` before merging, forcing a merge commit instead of a fast-forward.
- Run `git log --oneline --graph` to see the branch structure visually.
- Create two branches, commit different changes on each, and merge both into `main`.
