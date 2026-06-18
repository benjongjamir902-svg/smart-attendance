import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# STUDENTS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll_no TEXT UNIQUE,
    department TEXT,
    semester TEXT,
    year TEXT,
    gender TEXT,
    dob TEXT,
    phone TEXT,
    email TEXT UNIQUE,
    password TEXT,
    parent_name TEXT,
    parent_phone TEXT,
    address TEXT,
    status TEXT
)
""")

# TEACHERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS teachers(
    teacher_id TEXT PRIMARY KEY,
    teacher_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    department TEXT NOT NULL,
    desigination TEXT NOT NULL,
    subject TEXT NOT NULL,
    semester TEXT NOT NULL,
    password TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")

# ATTENDANCE TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no TEXT NOT NULL,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    status TEXT NOT NULL
)
""")

# NOW check teachers
cursor.execute("SELECT * FROM teachers")
print(cursor.fetchall())

conn.commit()
conn.close()

print("Database Created Successfully")