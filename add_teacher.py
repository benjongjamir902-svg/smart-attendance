import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("SELECT teacher_id, teacher_name, email FROM teachers")

for row in cursor.fetchall():
    print(row)

conn.close()