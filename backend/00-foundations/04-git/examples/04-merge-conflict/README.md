# Merge Conflict

*`00-foundations/04-git/examples/04-merge-conflict/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates creating a merge conflict by editing the same line on two branches, merging, resolving the conflict markers, and completing the merge.

## Concepts It Demonstrates

- [`10-merge-conflicts.md`](../../concepts/10-merge-conflicts.md), conflict markers and resolution

## How to Run

```bash
git checkout -b feature-discount
# edit line 5 of pricing.py to: return price * 0.90
git add pricing.py
git commit -m "10 percent discount"
git checkout main
# edit line 5 of pricing.py to: return price * 0.95
git add pricing.py
git commit -m "5 percent discount"
git merge feature-discount
```

## Sample Output

```
Auto-merging pricing.py
CONFLICT (content): Merge conflict in pricing.py
Automatic merge failed; fix conflicts and then commit the result.
```

The file `pricing.py` now contains:

```
<<<<<<< HEAD
return price * 0.95
=======
return price * 0.90
>>>>>>> feature-discount
```

Edit the file to keep the version you want, remove the markers, then:

```bash
git add pricing.py
git commit
```

## Try Changing

- Resolve the conflict by combining both versions instead of choosing one.
- Run `git merge --abort` to cancel the merge and start over.
- Create a conflict in a new file and resolve it.
