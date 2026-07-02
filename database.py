import mysql.connector
from config import *

def connect_db():
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        if connection.is_connected():
            print("✅ Connected to TeamForge Database")

        return connection

    except mysql.connector.Error as err:
        print("❌ Database Error:", err)
        return None