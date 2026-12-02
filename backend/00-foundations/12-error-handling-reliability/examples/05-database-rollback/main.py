"""Multi-step SQLite transaction with automatic rollback on failure."""

import sqlite3


def setup_accounts():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE accounts (id TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
    conn.execute("INSERT INTO accounts (id, balance) VALUES ('A', 500), ('B', 200)")
    conn.commit()
    return conn


def transfer(conn, src, dst, amount, simulate_failure=False):
    with conn:
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, src))
        if simulate_failure:
            raise RuntimeError("Simulated crash before crediting destination!")
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, dst))


def get_balances(conn):
    return {r["id"]: r["balance"] for r in conn.execute("SELECT id, balance FROM accounts ORDER BY id")}


if __name__ == "__main__":
    db = setup_accounts()
    print("Initial:", get_balances(db))
    try:
        transfer(db, "A", "B", 100, simulate_failure=True)
    except RuntimeError as exc:
        print("Transfer failed:", exc)
    print("After failed transfer (rolled back):", get_balances(db))
    transfer(db, "A", "B", 100, simulate_failure=False)
    print("After successful transfer:", get_balances(db))
