
import mysql.connector
from config.db_config import DB_CONFIG


def get_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")
            return connection

    except mysql.connector.Error as err:
        print("Database Connection Failed:", err)

    return None
