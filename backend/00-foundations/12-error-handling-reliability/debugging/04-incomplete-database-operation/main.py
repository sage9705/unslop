"""Broken multi-step database update committing halfway through."""

import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE accounts (id TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
conn.execute("INSERT INTO accounts VALUES ('A', 500), ('B', 200)")
conn.commit()


def transfer(src, dst, amount, fail_second_step=False):
    conn.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, src))
    conn.commit()  # Bug: commits step 1 before step 2 runs!
    if fail_second_step:
        raise RuntimeError("Network/DB failure before step 2!")
    conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, dst))
    conn.commit()


if __name__ == "__main__":
    try:
        transfer("A", "B", 100, fail_second_step=True)
    except RuntimeError as exc:
        print("Error:", exc)
    balances = {r["id"]: r["balance"] for r in conn.execute("SELECT id, balance FROM accounts")}
    print("After failed transfer (inconsistent!):", balances)
