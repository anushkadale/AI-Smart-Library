import sqlite3

conn = sqlite3.connect("library.db")

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS books(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
author TEXT,
genre TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
books_read INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS issued_books(
id INTEGER PRIMARY KEY AUTOINCREMENT,
book_id INTEGER,
user TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")