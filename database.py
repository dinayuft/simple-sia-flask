import mysql.connector
from mysql.connector import Error
from config import Config

def get_connection():
    try:
        print("HOST     :", Config.HOST)
        print("PORT     :", Config.PORT)
        print("USER     :", Config.USER)
        print("PASSWORD :", repr(Config.PASSWORD))
        print("DATABASE :", Config.DATABASE)

        connection = mysql.connector.connect(
            host=Config.HOST,
            port=Config.PORT,
            user=Config.USER,
            password=Config.PASSWORD,
            database=Config.DATABASE
        )

        print("BERHASIL TERHUBUNG KE DATABASE")
        return connection

    except Error as e:
        print("========== DATABASE ERROR ==========")
        print(e)
        print("====================================")
        return None