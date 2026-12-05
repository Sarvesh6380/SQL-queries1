import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
    )
    if connection.is_connected():
            cursor = connection.cursor()

    # Create Database
    cursor.execute("CREATE DATABASE IF NOT EXISTS LibraryDB")
    print("Database created successfully")

    # Connect database
    connection.database = "LibraryDB"
    '''
    # Create Table
    cursor.execute("""CREATE TABLE IF NOT EXISTS Books(
        BookID INT AUTO_INCREMENT PRIMARY KEY,
        Title VARCHAR(50) NOT NULL,
        Author VARCHAR(50) NOT NULL,
        Publication INT,
        Price FLOAT
    )""")
    print("Table created successfully")

    # Insert values

    insert_query = """INSERT INTO Books(Title, Author, Publication, Price) VALUES(%s, %s, %s, %s)
    values = [
        ("The Dark Knight", "Tom Cruise", 2020, 500),
        ("FireWings", "John Smith", 2021, 600),
        ("The Last Kingdom", "Michael Bay", 2022, 450),
        ("Shadow Hunter", "David Johnson", 2023, 860)]"""

    cursor.execute(insert_query)
    connection.commit()

    print("Values inserted successfully")

    # Drop Table
    cursor.execute("DROP TABLE IF EXISTS Books")
    print("Table dropped successfully")

    # Drop Database
    cursor.execute("DROP DATABASE IF EXISTS LibraryDB")
    print("Database dropped successfully")
'''
    
    
except Error as e:
    print(f"Error Ocuured - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()