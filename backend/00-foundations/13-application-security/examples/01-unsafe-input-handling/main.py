"""Comparing fragile string stripping vs. strict allowlist validation."""

ALLOWED_SORTS = {
    "created_at": "created_at ASC",
    "-created_at": "created_at DESC",
    "id": "id ASC",
}


def fragile_sanitize_sort(raw):
    # Fragile blacklist: easy to bypass or still invalid SQL
    return raw.replace(";", "").replace("--", "")


def safe_resolve_sort(raw):
    if raw not in ALLOWED_SORTS:
        raise ValueError(f"Invalid sort option: {raw!r}")
    return ALLOWED_SORTS[raw]


if __name__ == "__main__":
    malicious = "id; DROP TABLE tasks--"
    print("Fragile sanitize:", fragile_sanitize_sort(malicious))
    try:
        safe_resolve_sort(malicious)
    except ValueError as exc:
        print("Allowlist rejected:", exc)
    print("Allowlist accepted '-created_at':", safe_resolve_sort("-created_at"))
