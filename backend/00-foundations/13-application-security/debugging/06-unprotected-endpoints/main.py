"""Unprotected login endpoint allowing unlimited rapid attempts."""


def handle_login_attempt(client_ip, email):
    # Bug: no rate limiting applied!
    return 401, {"error": "Invalid credentials"}


if __name__ == "__main__":
    for i in range(1, 11):
        status, _ = handle_login_attempt("192.0.2.10", "ada@example.com")
        print(f"Attempt {i}: status={status}")
