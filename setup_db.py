# setup_db.py
import sqlite3

conn = sqlite3.connect("test.db")
cur = conn.cursor()

# Create a demo table
cur.execute("""
CREATE TABLE IF NOT EXISTS demo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    value TEXT
);
""")

# Insert some initial rows if empty
cur.execute("SELECT COUNT(*) FROM demo;")
if cur.fetchone()[0] == 0:
    cur.executemany(
        "INSERT INTO demo(value) VALUES (?);",
        [("Initial Row 1",), ("Initial Row 2",), ("Initial Row 3",)]
    )
    print("Database initialized with sample data.")
else:
    print("Database already has data.")

conn.commit()
conn.close()
