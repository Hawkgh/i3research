import sqlite3

conn = sqlite3.connect("i3research.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports (

    report_id TEXT PRIMARY KEY,

    stock TEXT,

    report_date TEXT,

    firm TEXT,

    target_price REAL,

    call TEXT,

    title TEXT,

    report_text TEXT

)
""")

conn.commit()

conn.close()

print("Database created successfully.")