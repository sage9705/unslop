"""Negative tests verifying expected error responses."""

import unittest


def register_user(existing_emails, payload):
    if not isinstance(payload, dict):
        return 400, {"error": {"code": "INVALID_JSON", "message": "Body must be an object."}}
    email = payload.get("email")
    if not isinstance(email, str) or "@" not in email:
        return 400, {"error": {"code": "VALIDATION_ERROR", "message": "Valid email required."}}
    normalized = email.strip().lower()
    if normalized in existing_emails:
        return 409, {"error": {"code": "CONFLICT", "message": "Email already registered."}}
    existing_emails.add(normalized)
    return 201, {"email": normalized}


class TestErrorHandling(unittest.TestCase):
    def setUp(self):
        self.emails = {"ada@example.com"}

    def test_non_dict_payload_returns_400(self):
        status, body = register_user(self.emails, ["not", "an", "object"])
        self.assertEqual(status, 400)
        self.assertEqual(body["error"]["code"], "INVALID_JSON")

    def test_invalid_email_returns_400(self):
        status, body = register_user(self.emails, {"email": "not-an-email"})
        self.assertEqual(status, 400)
        self.assertEqual(body["error"]["code"], "VALIDATION_ERROR")

    def test_duplicate_email_returns_409_conflict(self):
        status, body = register_user(self.emails, {"email": "ADA@example.com"})
        self.assertEqual(status, 409)
        self.assertEqual(body["error"]["code"], "CONFLICT")


if __name__ == "__main__":
    unittest.main()
