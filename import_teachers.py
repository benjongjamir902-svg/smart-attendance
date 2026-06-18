import csv
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

with open("Teachers.csv", "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        try:
            cursor.execute("""
            INSERT INTO teachers(
                teacher_id,
                teacher_name,
                phone,
                department,
                desigination,
                subject,
                semester,
                password,
                email
            )
            VALUES(?,?,?,?,?,?,?,?,?)
            """, (
                row['Teacher_ID'],
                row['Teacher_Name'],
                row['Phone'],
                row['Department'],
                row['Desigination'],
                row['Subject'],
                row['Semester'],
                row['Password'],
                row['Email']
            ))

        except Exception as e:
            print("Skipped:", e)

conn.commit()
conn.close()

print("Teachers Imported Successfully")