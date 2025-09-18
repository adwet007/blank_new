from src.main.databases.mysql_connector import *
import configparser
import os,sys

config = configparser.ConfigParser()
config.read(r"C:\Users\AdwetNaithani\OneDrive - AAYS ADVISORY PRIVATE LIMITED\Desktop\New folder\src\resources\config_file.ini")

def main():
    query="select * from labours_table"
    final_result=read_from_mysql(config,query)
    logger.info(f"{final_result}")



if __name__=="__main__":
    main()