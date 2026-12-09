# database.py
# This file only does one job: connect Python to MySQL.

import mysql.connector
from mysql.connector import Error


def get_connection():
    """Create and return a connection to the gaming_store database.
    Returns None if the connection fails."""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sarthak@30",   # <-- change this to YOUR MySQL password
            database="gaming_store"
        )
        return connection
    except Error as e:
        print("Could not connect to the database:", e)
        return None
