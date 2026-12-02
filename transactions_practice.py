import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE accounts (
        id INTEGER PRIMARY KEY,
        owner TEXT NOT NULL,
        balance INTEGER NOT NULL
    )
""")
conn.executemany(
    "INSERT INTO accounts (id, owner, balance) VALUES (?, ?, ?)",
    [(1, "Anna", 100), (2, "Boris", 50)],
)
conn.commit()


def show(text):
    print(text)
    for row in conn.execute("SELECT owner, balance FROM accounts ORDER BY id"):
        print(row)


def transfer(from_id, to_id, amount):
    conn.execute(
        "UPDATE accounts SET balance = balance - ? WHERE id = ?",
        (amount, from_id),
    )
    balance = conn.execute(
        "SELECT balance FROM accounts WHERE id = ?", (from_id,)
    ).fetchone()[0]
    if balance < 0:
        raise ValueError("not enough money")
    conn.execute(
        "UPDATE accounts SET balance = balance + ? WHERE id = ?",
        (amount, to_id),
    )

#
# transfer(1, 2, 30)
# conn.commit()
show("BEFORE  transfer of 30:")
#
# try:
#     transfer(1, 2, 500)
# except ValueError as error:
#     print("Error:", error)
# show("After the error:")


try:
    with conn:
        transfer(1, 2, 500)
except ValueError as error:
    print("Error:", error)
#
# conn.rollback()
show("With conn, error:")


with conn:
    transfer(2, 1, 20)
show("With conn, success:")

conn.close()