import pytest

from config.db_configuration import *
#way 1
# oracledb.init_oracle_client('C:\\Users\\AKSHAY DAFALE\\Downloads\\instantclient-basic-windows.x64-23.26.1.0.0\\instantclient_23_0')
# oracle_connection=oracledb.connect(user='system',password='system',dsn=oracledb.makedsn(host='localhost',port=1521,sid='xe'))

#way 2 - mostly used
from sqlalchemy import create_engine
from logger.log_genrator import loggen
logger=loggen()
@pytest.fixture()
def db_connection():
    logger.info("DB Connection started.... ")
    oracle_connection = create_engine(f"oracle+oracledb://{ORACLE_USERNAME}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/{ORACLE_SERVICE}").connect()
    logger.info("DB Connected Successfully")
    yield oracle_connection
    oracle_connection.close()
    logger.info("DB Connection has been closed")




