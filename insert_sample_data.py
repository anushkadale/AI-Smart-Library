import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()

books = [
("Python Programming","John Smith","Technology"),
("Machine Learning Basics","Sarah Lee","AI"),
("Deep Learning Guide","Andrew White","AI"),
("Data Science Handbook","David Brown","Technology")
]

cur.executemany(
"INSERT INTO books(title,author,genre) VALUES(?,?,?)",
books
)

conn.commit()
conn.close()

print("Books Added")