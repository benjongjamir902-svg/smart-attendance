# -*- coding: utf-8 -*-
"""
Created on Thu Jun 18 17:50:52 2026

@author: Benjong
"""

import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM teachers")

for row in cursor.fetchall():
    print(row)

conn.close()