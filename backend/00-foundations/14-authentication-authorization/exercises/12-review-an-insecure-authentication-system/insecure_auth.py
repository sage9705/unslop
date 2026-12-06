"""Intentionally insecure authentication system for audit exercise."""

USERS = {}
SESSIONS = {}
NEXT_SESSION_ID = 1


def register(email, password):
    # Flaw 1: stores plaintext password
    USERS[email] = {"email": email, "password": password, "role": "member"}
    return 201, USERS[email]  # Flaw 2: returns password in response


def login(email, password):
    global NEXT_SESSION_ID
    if email not in USERS:
        return 401, {"error": "Email does not exist"}  # Flaw 3: account enumeration
    if USERS[email]["password"] != password:
        return 401, {"error": "Wrong password"}
    sid = str(NEXT_SESSION_ID)  # Flaw 4: sequential predictable session ID
    NEXT_SESSION_ID += 1
    SESSIONS[sid] = email
    return 200, {"session_id": sid}


def logout(session_id):
    # Flaw 5: forgets to delete/revoke session on server!
    return 200, {"message": "Logged out"}


def delete_task(task, request_body):
    # Flaw 6: trusts client-supplied user_id instead of session
    if task["owner"] != request_body.get("user_id"):
        return 403, {"error": "Forbidden"}
    return 204, None
