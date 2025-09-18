from loguru import logger
import mysql.connector
from main.encrypt_decrypt.encrypt_decrypt_1 import decrypt
def read_from_mysql(config,query):
    try:
        connection = mysql.connector.connect(
        host=config["mysql_databases"]["host"],
        user=config["mysql_databases"]["user"],
        password=decrypt(config["mysql_databases"]["password"]),
        database=config["mysql_databases"]["databases"])

        # logger.info(f"{connection}")
        cursor=connection.cursor()
        cursor.execute(query)
        result=cursor.fetchall()
        logger.info(f"{result}")
        # logger.info("query done in databases")
        return result
    except Exception as e:
        logger.info(f"error occured in mysqldb{e}")
        raise e
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
