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

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        database="employeedb",
        user="root",
        password="root",
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print(f"Connected successfully to database: {connection.database}")

        insert_employee_query = """
            INSERT INTO employees
                (FirstName, LastName, Email, Salary, Gender, DepartmentID)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        ''' data_to_insert = [
            ("Rahul", "Sharma", "Aahul@gmail.com", 70000, "M", 1),
            ("Vriya", "Verma", "Vriya@gmail.com", 60000, "F", 2),
            ("Omit", "Patel", "Omit@gmail.com", 55000, "M", 3),
        ]
        cursor.executemany(insert_employee_query, data_to_insert)

        insert_dept_query = """
            INSERT INTO departments (DepartmentID, DepartmentName, Location)
            VALUES (%s, %s, %s)
        """
        dept_values = [
            (7, "Social Media", "Mumbai"),
            (8, "PR", "Pune"),
            (10, "NGO", "Bangalore"),
        ]
        cursor.executemany(insert_dept_query, dept_values)

        update_query = """
            UPDATE employees
            SET LastName = 'Sharma'
            WHERE FirstName = 'Virat'
        """
        parent_query = "Delete From employee_project where EmployeeID = 1 "
        cursor.execute(parent_query)
        connection.commit()

        query = "Delete From employees where FirstName = 'Rahul' "
        cursor.execute(query)
        connection.commit()
        print("All SQL operations committed successfully.")
        
        cursor.execute("SELECT * FROM departments")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)
        
        query = "SELECT * FROM employees ORDER BY FirstName"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)
        '''
        query = "SELECT E.EmployeeID, E.FirstName, E.LastName,P.ProjectName FROM Employees E JOIN Employee_Project EP ON E.EmployeeID= EP.EmployeeID JOIN Projects P ON EP.ProjectID=P.ProjectID"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

except Error as e:
    if connection is not None and connection.is_connected():
        connection.rollback()
    print(f"Error occurred: {e}")

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()