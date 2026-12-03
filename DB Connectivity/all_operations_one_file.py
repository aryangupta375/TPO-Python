# mysql.connector lets Python talk to a MySQL database
import mysql.connector

connection = None
cursor = None

try:
    # connect() opens the connection using these details
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="university_db"
    )

    if connection.is_connected():
        # cursor is the tool that sends SQL commands to the database
        cursor = connection.cursor()

        # HOW TO USE THIS FILE:
        # Remove the # from ONE block below, run the file,
        # then put the # back before trying the next block.

        # ---------- 1. Insert one student ----------
        # query = """INSERT INTO students (S_ID, S_Name, Gender, City, D_ID, Admission_Year)
        # VALUES (111, 'John', 'Male', 'Panvel', 4, 2023)"""
        # cursor.execute(query)
        # connection.commit()
        # print("Student inserted")

        # ---------- 2. Insert one student using %s ----------
        # Each %s is a blank, filled in order by the values
        # query = """INSERT INTO students (S_ID, S_Name, Gender, City, D_ID, Admission_Year)
        # VALUES (%s, %s, %s, %s, %s, %s)"""
        # values = (113, "Bob", "Male", "Mumbai", 3, 2024)
        # cursor.execute(query, values)
        # connection.commit()
        # print("Student inserted")

        # ---------- 3. Insert many departments ----------
        # Run this BEFORE block 4, because department 13 must exist first
        # query = "INSERT INTO dept (D_ID, D_Name, HOD) VALUES (%s, %s, %s)"
        # values = [
        #     (11, "AIML", "Dr. Mahore"),
        #     (12, "DS", "Dr. Mal"),
        #     (13, "AUTO", "Dr. Kohli")
        # ]
        # executemany() runs the same command once for every item in the list
        # cursor.executemany(query, values)
        # connection.commit()
        # print("Departments inserted")

        # ---------- 4. Update a student's department ----------
        # WHERE picks which student to change. Without WHERE, ALL students change!
        # query = "UPDATE students SET D_ID = 13 WHERE S_ID = 111"
        # cursor.execute(query)
        # connection.commit()
        # print("Student department updated")

except mysql.connector.Error as e:
    print("Error while connecting to MySQL:", e)

# finally always runs, so the connection is always closed
finally:
    if connection is not None:
        if connection.is_connected():
            cursor.close()
            connection.close()