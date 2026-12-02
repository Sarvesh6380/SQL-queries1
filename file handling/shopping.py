'''import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        database='employeedb',
        user='root',
        password='root'
    )
    if connection.is_connected():
        cursor = connection.cursor()
        print(f"Connected successfully to database: {connection.database}")

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
'''


import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        database='employeedb',
        user='root',
        password='root'
    )
    if connection.is_connected():
        cursor = connection.cursor()
        INSERT_QUERY = """INSERT INTO Employees
(FirstName, LastName, Email, Salary, Gender, DepartmentID)
VALUES (%s, %s, %s, %s, %s, %s)"""
        data_to_insert = [
            ('Rahul', 'Sharma', 'Aahul@gmail.com', 70000, 'M', 1),
            ('Vriya', 'Verma', 'Vriya@gmail.com', 60000, 'F', 2),
            ('Omit', 'Patel', 'Omit@gmail.com', 55000, 'M', 3)
        ]
        cursor.executemany(INSERT_QUERY, data_to_insert)
        connection.commit()
except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()