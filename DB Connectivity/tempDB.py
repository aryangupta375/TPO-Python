import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="arya",
    )
    
    if connection.is_connected():
        cursor = connection.cursor()

        #query = "CREATE DATABASE tempDB"
        #cursor.execute(query)
        #connection.commit()

        query ="USE tempDB"
        cursor.execute(query)
        connection.commit()
        
        query ="""CREATE TABLE Location(
                    LOC_ID INT PRIMARY KEY,
                    Street VARCHAR(50),
                    City VARCHAR(50),
                    District VARCHAR(50),
                    Pincode INT,
                    State VARCHAR(50)
                    )"""
        cursor.execute(query)
        connection.commit()


except mysql.connector.Error as e:
    print("Error while cnnecting to MySQL: ", e)

finally:
    if connection is not None:
        if connection.is_connected():
            cursor.close()
            connection.close()