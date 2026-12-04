"""Configuration module with hardcoded secrets."""

# Bug: credentials hardcoded in source code
DB_PASSWORD = "prod-db-password-2026"
API_SIGNING_KEY = "sk_live_hardcoded_secret_key"


def get_config():
    return {"db_password": DB_PASSWORD, "signing_key": API_SIGNING_KEY}


if __name__ == "__main__":
    print("Loaded config with hardcoded secrets:", get_config())
