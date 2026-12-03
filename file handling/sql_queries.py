import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        database="university_db",
        user="root",
        password="root",
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print(f"Connected successfully to database: {connection.database}")

        '''insert_student_query = """
        #    INSERT INTO student_info1
        #        (Student_id, Student_Name, Gender, City, Dept_id, Admission_year)
        #    VALUES (%s, %s, %s, %s, %s, %s)
        #"""
        #students_to_insert = [
        #    (101, "Aarav Sharma", "M", "Mumbai", 1, 2025),
        #    (102, "Diya Verma", "F", "Pune", 2, 2025),
        #]
        #cursor.executemany(insert_student_query, students_to_insert)
        #connection.commit()

        #insert_dept_query = """
        #    INSERT INTO dept (Dept_id, Dept_Name)
        #    VALUES (%s, %s)
        #"""
        #dept_values = [
        #    (1, "Computer Engineering"),
        #    (2, "AI & Data Science"),
        #]
        #cursor.executemany(insert_dept_query, dept_values)
        #connection.commit()

        #cursor.execute(
        #    "UPDATE student_info1 SET City = %s WHERE Student_id = %s",
        #    ("Panvel", 101),
        #)
        #cursor.execute("DELETE FROM enrollments WHERE Student_id = %s", (101,))
        #cursor.execute("DELETE FROM student_info1 WHERE Student_id = %s", (101,))
        #connection.commit() '''

        join_query = """
            SELECT
                s.Student_id,
                s.Student_Name,
                s.City,
                c.Course_Name
            FROM student_info1 s
            JOIN enrollments e ON s.Student_id = e.Student_id
            JOIN courses c ON e.Course_id = c.Course_id
        """
        cursor.execute(join_query)
        results = cursor.fetchall()
        for row in results:
            print(row)

except Error as e:
    if connection is not None and connection.is_connected():
        connection.rollback()
    print(f"Error occurred: {e}")

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()