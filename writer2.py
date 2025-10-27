# writer2.py
import sqlite3

conn = sqlite3.connect("test.db", timeout=30)
cur = conn.cursor()

try:
    print("Writer2: Trying to start IMMEDIATE transaction...")
    cur.execute("BEGIN IMMEDIATE;")
    cur.execute("INSERT INTO demo(value) VALUES ('Writer2 writing...');")
    conn.commit()
    print("Writer2: Wrote successfully.")
except sqlite3.OperationalError as e:
    print("Writer2: Failed due to lock ->", e)
finally:
    conn.close()
