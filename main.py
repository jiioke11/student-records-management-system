import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# i & iii: id is the primary key
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        year_of_birth INTEGER
    )
""")

# ii: records (INSERT OR IGNORE so re-running doesn't crash on duplicate ids)
students = [
    (1,  "Peter",    "Lee",      "plee@university.edu",      1992),
    (2,  "Jonathan", "Edwards",  "jedwards@university.edu",  1994),
    (3,  "Marilyn",  "Johnson",  "mjohnson@university.edu",  1993),
    (6,  "Joe",      "Kim",      "jkim@university.edu",      1992),
    (12, "Haley",    "Martinez", "hmartinez@university.edu", 1993),
    (14, "John",     "Mfume",    "jmfume@university.edu",    1991),
    (15, "David",    "Letty",    "dletty@university.edu",    1995),
]
cursor.executemany("INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?, ?)", students)

cursor.execute("SELECT id, first_name, last_name, email FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.commit()
conn.close()  # iv
