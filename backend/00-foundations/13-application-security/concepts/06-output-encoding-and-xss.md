# Output Encoding and XSS

*`00-foundations/13-application-security/concepts/06-output-encoding-and-xss.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens if a user submits a task title containing `<script>...</script>`, and another user's browser renders it in an HTML page?

---

## Cross-Site Scripting (XSS)

If a backend or frontend inserts untrusted text directly into HTML:

```python
html = f"<h1>{task['title']}</h1>"
```

And `task['title']` is `<script>alert('xss')</script>`, the browser executes that JavaScript in the victim's session!

## Context-Aware Output Encoding

When rendering untrusted text into HTML, encode special characters (`<` → `&lt;`, `>` → `&gt;`, `&` → `&amp;`, `"` → `&quot;`) using `html.escape(text)` (or a template engine with auto-escaping):

```python
import html
safe_html = f"<h1>{html.escape(task['title'])}</h1>"
```

Now the browser displays `<script>...` as harmless visible text rather than executing it. *(We will revisit browser-side XSS defenses in depth in the Frontend section.)*

---

## Where This Shows Up

Even JSON APIs feed web frontends—never assume stored user text is safe to inject raw into HTML templates or emails.

---

## Try It

Run `python -c "import html; print(html.escape('<script>alert(1)</script>'))"` to see how HTML encoding neutralizes tags.

---

## What You Need to Understand

- XSS occurs when untrusted data is rendered as executable HTML/JavaScript in a browser.
- Use context-aware output encoding (`html.escape` / auto-escaping templates) whenever placing data into HTML.

---

## Checkpoint

1. What is Cross-Site Scripting (XSS)?
2. Why is encoding on *output* (`html.escape`) more reliable than trying to guess and strip HTML tags on input?
