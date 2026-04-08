"""Demonstrate sqlite3 usage with an in-memory database."""

import sqlite3


def demo():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
    cur.execute("INSERT INTO items (name) VALUES (?)", ("apple",))
    conn.commit()
    cur.execute("SELECT name FROM items WHERE id = 1")
    row = cur.fetchone()
    conn.close()
    return {"item": row[0]}
