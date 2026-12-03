# mysql.connector lets Python talk to a MySQL database
import mysql.connector

connection = None
cursor = None

# try: the connection can fail (wrong password, MySQL not running)
try:
    # connect() opens the connection using these details
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="employeedb"
    )

    if connection.is_connected():
        # cursor is the tool that sends SQL commands to the database
        cursor = connection.cursor()
        print("Connected to MySQL successfully")

except mysql.connector.Error as e:
    print("Error while connecting to MySQL:", e)

# finally always runs, so the connection is always closed
finally:
    if connection is not None:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Connection closed")