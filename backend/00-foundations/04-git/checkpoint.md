# Git Checkpoint

*`backend/00-foundations/04-git/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, that is useful information. Go back to the relevant file in `concepts/` or `workflow/` and spend more time there.

The bar is simple: you should be able to sit down with a local git repository, track changes, commit them, create and merge branches, resolve a conflict, and explain what is happening at each step without reading it off the screen.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first. If you get stuck on one, that tells you exactly where to go back and review.

1. What is the difference between the working directory, the staging area (index), and the git repository?
2. What does a commit actually store: a diff, or a snapshot? What does that mean for how you should think about commits?
3. What is the difference between `git add`, `git commit`, and `git push`? Where does each one's data end up?
4. What does a branch actually point to in git? What happens when you create one, switch to one, or delete one?
5. What is the difference between a fast-forward merge and a merge that creates a merge commit?
6. What is the difference between `git fetch`, `git pull`, and `git push`?
7. What does `.gitignore` do? Does it remove files that are already tracked?
8. When you hit a merge conflict, what does git put into the conflicted file, and what do you do to resolve it?

---

## Part 2: Build Something New

Every workflow so far has described its steps in detail. This one leaves the execution to you.

**The problem:** Build a tiny command-line "shopping list" tracker. A single script, or even just a README and a data file, is fine. The code itself is not the point. The real deliverable is using git the way it is meant to be used: small, meaningful commits, branches for separate lines of work, merging when done, and recovering when something goes wrong.

### Setup

1. Make a new empty folder anywhere, for example `shopping-list/`.
2. Inside it, initialize a git repo with `git init`.
3. Set your user name and email with `git config` if you haven't already, using `user.name` and `user.email`.

### What the git workflow must do

Work through it the way the rest of Unslop has taught you:

- **Make your first commit.** Create an initial file, such as README.md or shopping-list.py. Stage it with `git add`, then commit with a clear message.
- **Make at least three more small, meaningful commits.** Each commit should touch one logical change and have a descriptive message explaining what changed and why.
- **Inspect your history.** Run `git log --oneline` to see the commit list. Use `git show` or `git diff` to look at what a specific commit changed.
- **Work on a branch.** Create a feature branch, such as `add-categories`. Switch to it, add a feature, and commit there.
- **Switch back to main**, make an unrelated change, and commit there.
- **Merge the feature branch into main.**
- **Create and resolve a merge conflict.** On main, edit a line. On a branch, edit the same line differently. Merge. Resolve the conflict by editing the file. Stage the resolution with `git add`, then commit.
- **Use `.gitignore`.** Add an ignore rule, such as `__pycache__/` or a `.env` file. Stage it and commit it. Confirm that ignored files do not show up in `git status`.

### Then break it on purpose

Make a change you regret: edit a file, or commit something you should not have. Then undo it:

- For an uncommitted mistake, use `git restore` or `git checkout -- <file>` to bring the file back to its last committed state.
- For a bad commit, use `git revert` to create a new commit that undoes it. You may amend or undo the commit however is appropriate.

Afterward, `git status` should be clean and `git log` should tell a coherent story.

### Verify your work

From inside your folder:

- `git status` should report a clean working tree.
- `git log --oneline` should show your commits in order, each with a clear message.
- `git branch` should list your branches.
- Each commit message should describe a single logical change, not a laundry list.

---

## Part 3: The Final Question

Close the file. Do not look at your repository or your terminal history.

Can you explain, from memory, what a commit actually stores, how a branch differs from a commit, what a merge does, what a conflict looks like, and how you resolved the one you created?

If yes, you are ready to move on. If not, that is useful information. Go back to the part that felt uncertain: `concepts/06-commits.md`, `concepts/08-branches.md`, `concepts/09-merging.md`, `concepts/10-merge-conflicts.md`, or `workflow/03-working-with-branches.md`. Return when it feels solid.

---

## What's Next

Once this genuinely feels solid, move on to the next module in the Foundations path. Git gives you a safety net for your work: a history of every change you can search, compare, and return to. Everything you build after this gets that same safety net by default.

Everything you just practiced, tracking small changes, branching and merging, resolving conflicts, recovering from mistakes, is the same skill you will use on real projects: a solo script or a team codebase, the scale changes, the way you think about it does not.
