# writer1.py
import sqlite3, time

conn = sqlite3.connect("test.db", timeout=30)
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS demo(id INTEGER PRIMARY KEY, value TEXT);")

print("Writer1: Starting IMMEDIATE transaction and locking DB...")
cur.execute("BEGIN IMMEDIATE;")  # lock for writing

cur.execute("INSERT INTO demo(value) VALUES ('Writer1 writing...');")
print("Writer1: Inserted row, now sleeping for 10 seconds...")
time.sleep(15)

conn.commit()
print("Writer1: Commit done and lock released.")
conn.close()
