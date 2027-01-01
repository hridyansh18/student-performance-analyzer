import os
import mysql.connector
from mysql.connector import Error


def connect_database():
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "student_management"),
        )
    except Error as err:
        print(f"Database connection error: {err}")
        return None