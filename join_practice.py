import sqlite3

conn = sqlite3.connect(":memory:")

conn.execute("""
    CREATE TABLE authors (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        country TEXT NOT NULL
    )
""")
conn.execute("""
    CREATE TABLE books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author_id INTEGER REFERENCES authors(id)
    )
""")

conn.executemany(
    "INSERT INTO authors (id, name, country) VALUES (?, ?, ?)",
    [(1, "Tolkien", "UK"), (2, "Herbert", "USA"), (3, "Rowling", "UK")],
)
conn.executemany(
    "INSERT INTO books (id, title, author_id) VALUES (?, ?, ?)",
    [(1, "The Hobbit", 1), (2, "Dune", 2), (3, "The Lord of the Rings", 1)],
)

print("INNER JOIN:")
rows = conn.execute("""
    SELECT books.title, authors.name
    FROM books
    JOIN authors ON books.author_id = authors.id
    ORDER BY books.id
""").fetchall()
for row in rows:
    print(row)

print("LEFT JOIN:")
rows = conn.execute("""
    SELECT authors.name, books.title
    FROM authors
    LEFT JOIN books ON books.author_id = authors.id
    ORDER BY authors.id, books.id
""").fetchall()
for row in rows:
    print(row)



print("My JOIN:")
rows = conn.execute("""
    SELECT books.title
    FROM books 
    LEFT JOIN authors 
    ON books.author_id = authors.id
    WHERE authors.country  = ?
    ORDER BY  books.id
""", ('UK',)).fetchall()
for row in rows:
    print(row)