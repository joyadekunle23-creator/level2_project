import mysql.connector


def mycon():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Omoniyi28",
        database="bank_system"
    )
