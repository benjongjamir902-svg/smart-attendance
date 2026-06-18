# -*- coding: utf-8 -*-
"""
Created on Mon Jun 15 12:11:44 2026
@author: Benjong
"""

from flask import Flask, render_template, request, redirect, session, send_from_directory
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "smartattendance"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ==================================
# DATABASE CREATE
# ==================================
def init_db():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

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

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teachers(
        teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
        teacher_name TEXT,
        department TEXT,
        designation TEXT,
        subject TEXT,
        semester TEXT,
        password TEXT,
        email TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ==================================
# HOME
# ==================================
@app.route('/')
def home():
    return render_template("home.html")

# ==================================
# STUDENT REGISTER
# ==================================
@app.route('/student-register')
def student_form():
    return render_template("student_account_register.html")

@app.route('/create-account', methods=['POST'])
def create_account():

    email = request.form['email']
    password = request.form['password']
    confirm_password = request.form['confirm_password']

    if password != confirm_password:
        return "<h2>Passwords do not match</h2>"

    session['email'] = email
    session['password'] = password

    return redirect('/student-biodata')

@app.route('/student-biodata')
def student_biodata():
    return render_template("student_biodata.html")

# ==================================
# BIO DATA INSERT
# ==================================
@app.route('/bio_data', methods=['POST'])
def bio_data():

    email = session.get('email')
    password = session.get('password')

    name = request.form['name']
    roll_no = request.form['roll_no']
    department = request.form['department']
    semester = request.form['semester']
    year = request.form['year']
    gender = request.form['gender']
    dob = request.form['dob']
    phone = request.form['phone']

    parent_name = request.form['parent_name']
    parent_phone = request.form['parent_phone']
    address = request.form['address']

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO students(
            name,roll_no,department,semester,year,
            gender,dob,phone,email,password,
            parent_name,parent_phone,address,status
        )
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            name, roll_no, department, semester, year,
            gender, dob, phone, email, password,
            parent_name, parent_phone, address,
            "Approved"
        ))

        conn.commit()

    except:
        conn.close()
        return "<h2>Student Already Exists</h2>"

    conn.close()

    student_folder = os.path.join(UPLOAD_FOLDER, roll_no)
    os.makedirs(student_folder, exist_ok=True)

    video = request.files.get('verification_video')

    if not video or video.filename == "":
       return "<h2>Please upload a verification video.</h2>"

    if not video.filename.lower().endswith(".mp4"):
       return "<h2>Only MP4 videos are allowed.</h2>"



    video.save(os.path.join(student_folder, "verification.mp4"))

    return "<h2>Registration Successful</h2><a href='/'>Home</a>"
# ==================================
# VIDEO UPLOAD
# ==================================
@app.route('/upload-video', methods=['POST'])
def upload_video():

    roll_no = request.form['roll_no']

    video = request.files.get('verification_video')

    if not video or video.filename == "":
        return "<h2>Please upload a verification video.</h2>"

    if not video.filename.lower().endswith(".mp4"):
        return "<h2>Only MP4 videos are allowed.</h2>"

    video.seek(0, os.SEEK_END)
    size = video.tell()
    video.seek(0)

    MAX_SIZE = 20 * 1024 * 1024

    if size > MAX_SIZE:
        return "<h2>Video size must not exceed 20 MB.</h2>"

    student_folder = os.path.join(UPLOAD_FOLDER, roll_no)
    os.makedirs(student_folder, exist_ok=True)

    video.save(os.path.join(student_folder, "verification.mp4"))

    return "<h2>Video Uploaded Successfully</h2>"
# ==================================
# STUDENT LOGIN
# ==================================
@app.route('/student-login', methods=['GET', 'POST'])
def student_login():

    if request.method == "GET":
        return render_template("student_login.html")

    email = request.form['email']
    password = request.form['password']

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM students
    WHERE email=? AND password=?
    """, (email, password))

    student = cursor.fetchone()
    conn.close()

    if student:
        session['student'] = student[2]
        return render_template("student_dashboard.html", student=student)

    return "<h2>Invalid Login</h2>"

# ==================================
# TEACHER REGISTER
# ==================================
@app.route('/teacher-register', methods=['GET', 'POST'])
def teacher_register():

    if request.method == "GET":
        return render_template("teacher_register.html")
    teacher_id = request.form['teacher_id']
    teacher_name = request.form['teacher_name']
    phone = request.form['phone']
    department = request.form['department']
    desigination = request.form['desigination']
    subject = request.form['subject']    
    semester = request.form['semester']
    password = request.form['passwod']
    email = request.form['email']

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO teachers(
        teacher_id,teacher_name,phone,department,desigination,subject,semester,
        password,email
    )
    VALUES(?,?,?,?,?,?,?,?,?)
    """, (
        teacher_id,teacher_name,phone,department,desigination,subject, semester,
        password,email
    ))

    conn.commit()
    conn.close()

    return "<h2>Teacher Registered Successfully</h2>"

@app.route('/teacher-login', methods=['GET', 'POST'])
def teacher_login():

    if request.method == "GET":
        return render_template("teacher_login.html")

    teacher_id = request.form['teacher_id']
    password = request.form['password']

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM teachers
    WHERE teacher_id=? AND password=?
    """, (teacher_id, password))

    teacher = cursor.fetchone()

    conn.close()

    if teacher:
        print("Teacher ID:", teacher_id)
        print("Password:", password)
        print("Database Result:", teacher)
        session['teacher_id'] = teacher[0]
        session['teacher_name'] = teacher[1]
        session['teacher_department'] = teacher[3]
        session['teacher_semester'] = teacher[6]

        return redirect('/teacher-dashboard')

    return "<h2>Invalid Login</h2>"

@app.route('/teacher-dashboard')
def teacher_dashboard():

    if 'teacher_id' not in session:
        return redirect('/teacher-login')

    dept = session['teacher_department']
    sem = session['teacher_semester']

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM students
    WHERE department=? AND semester=?
    """, (dept, sem))

    students = cursor.fetchall()

    conn.close()

    return render_template(
        "teacher_dashboard.html",
        students=students
    )
# ==================================
# ADMIN LOGIN
# ==================================
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'GET':
        return render_template('admin_login.html')

    username = request.form['username']
    password = request.form['password']

    if username == "admin" and password == "admin123":
        return redirect('/admin')

    return "Invalid Admin Login"

@app.route('/admin')
def admin():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template("admin_dashboard.html", students=students)

@app.route('/approve/<roll_no>')
def approve_student(roll_no):

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE students SET status='Approved'
    WHERE roll_no=?
    """, (roll_no,))

    conn.commit()
    conn.close()

    return redirect('/admin')

# ==================================
# EDIT PROFILE
# ==================================
# ==================================
# EDIT PROFILE
# ==================================
@app.route('/edit-profile/<roll_no>', methods=['GET', 'POST'])
def edit_profile(roll_no):

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    if request.method == 'POST':

        cur.execute("""
        UPDATE students SET
            name=?, roll_no=?, department=?, semester=?, year=?,
            gender=?, dob=?, phone=?, email=?, parent_name=?,
            parent_phone=?, address=?
        WHERE roll_no=?
        """, (
            request.form['name'],
            request.form['roll_no'],
            request.form['department'],
            request.form['semester'],
            request.form['year'],
            request.form['gender'],
            request.form['dob'],
            request.form['phone'],
            request.form['email'],
            request.form['parent_name'],
            request.form['parent_phone'],
            request.form['address'],
            roll_no
        ))

        conn.commit()

        student_folder = os.path.join(UPLOAD_FOLDER, roll_no)
        os.makedirs(student_folder, exist_ok=True)

        video = request.files.get('verification_video')

        if video and video.filename:

            if not video.filename.lower().endswith(".mp4"):
                conn.close()
                return "<h2>Only MP4 videos are allowed.</h2>"

            video.seek(0, os.SEEK_END)
            size = video.tell()
            video.seek(0)

            MAX_SIZE = 20 * 1024 * 1024

            if size > MAX_SIZE:
                conn.close()
                return "<h2>Video size must not exceed 20 MB.</h2>"

            video.save(os.path.join(student_folder, "verification.mp4"))

        conn.close()
        return "<h2>Profile Updated Successfully</h2>"

    cur.execute("SELECT * FROM students WHERE roll_no=?", (roll_no,))
    student = cur.fetchone()

    conn.close()

    return render_template("edit_profile.html", student=student)
 
# ==================================
# LOGOUT
# ==================================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ==================================
# RUN
# ==================================
if __name__ == '__main__':
    app.run(debug=True)