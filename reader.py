# reader.py
import sqlite3, time

conn = sqlite3.connect("test.db", timeout=10)
cur = conn.cursor()

print("Reader: Reading rows from DB...")
rows = cur.execute("SELECT * FROM demo;").fetchall()
for row in rows:
    print("Reader sees:", row)

conn.close()
