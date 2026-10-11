# What Is Version Control

*`00-foundations/04-git/concepts/01-what-is-version-control.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Why do we need a tool to track changes? Can't we just save files and remember what we did?

---

## The Problem With Remembering

Imagine you are editing the shop's pricing script. You make a change, then another, then realize the third one broke the checkout total. You want the version from this morning. You do not have it. You saved over it.

So you start copying files: `pricing.py`, `pricing_backup.py`, `pricing_v2.py`, `pricing_final.py`, `pricing_final_REAL.py`. Soon you cannot tell which copy has the fix, which has the bug, and which is just a draft. That is version control done by hand, and it does not scale.

Version control is a system that records every change you make to a set of files, so you can always answer three questions:

1. What changed?
2. When did it change?
3. Why did it change?

Without version control, you can answer none of those reliably. With it, you can answer all of them for every file in your project, going back to the very first commit.

---

## A Timeline of Changes

Think of version control as a diary for your project. Every time you reach a point worth remembering, you write an entry. That entry is called a **commit**. A commit stores a complete snapshot of every tracked file at that moment, plus a message describing what you did and why.

```
commit 1: initial shop catalog
commit 2: add pricing logic
commit 3: fix checkout total bug
commit 4: add discount feature
```

If commit 4 breaks something, you can go back to commit 3. You can compare commit 4 against commit 3 to see exactly what changed. You never need `pricing_final_REAL.py` again.

---

## Where This Shows Up

Every professional codebase uses version control. A web server's configuration, a database's schema, an API's route handlers. All of it lives under version control because someone will need to know, six months from now, why a line was added and what it replaced. Version control is not optional infrastructure. It is how teams agree on what the code is, at any moment in time.

---

## Try It

Look at a project you have worked on. Do you have more than one copy of any file? Do you have files with names like `backup`, `final`, or `old`? That is version control happening manually, and it is exactly what git replaces.

---

## What You Need to Understand

- version control records changes to files over time
- each recorded change is a commit: a snapshot plus a message
- you can return to any earlier commit, compare any two commits, and see who changed what and why
- without version control, you rely on memory and file copies, which fail silently

---

## Exercise

Open a project you have worked on. List every file you have more than one copy of. For each copy, write down what you think is different between the copies. Then admit that you cannot be certain without opening each one. That uncertainty is what version control eliminates.

---

## Checkpoint

Explain, in your own words:

1. What three questions does version control let you answer about any file?
2. Why do file names like `final_v2_REAL.py` fail as a version control strategy?
3. What is a commit, and what two things does it store?
