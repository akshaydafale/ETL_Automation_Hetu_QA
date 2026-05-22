
import pytest
import pandas as pd
#database connection
import pandas as pd
import oracledb
from sqlalchemy import create_engine
from config.db_configuration import *
#way 1
# oracledb.init_oracle_client('C:\\Users\\AKSHAY DAFALE\\Downloads\\instantclient-basic-windows.x64-23.26.1.0.0\\instantclient_23_0')
# oracle_connection=oracledb.connect(user='system',password='system',dsn=oracledb.makedsn(host='localhost',port=1521,sid='xe'))

#way 2 - mostly used
# oracle_connection = create_engine(f"oracle+oracledb://{ORACLE_USERNAME}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/{ORACLE_SERVICE}")

'''
def verify_Test_data_extraction_from_sales_file_to_stage(self):
    print('verify_Test_data_extraction_from_sales_file_to_stage - started...')
    try:
        df_sales_file = pd.read_csv('C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\sales_data.csv')
        df_sales_db = pd.read_sql('select * from stg_sales', oracle_connection)
        assert df_sales_file.equals(df_sales_db), f'ERROR: df_sales_file and df_sales_db do not match'
    except Exception as e:
        print(f'Got Exception : ', e)
'''
from test_script_library.conftest import *
from logger.log_genrator import loggen
logger=loggen()

# This is ideal test case to study
def verify_Test_data_extraction_from_file_to_stage_table(file_type,file_path,table_name,db_connection,test_case_name):
    try:
        if file_type == 'csv':
            df_file=pd.read_csv(file_path)
        elif file_type == 'json':
            df_file = pd.read_json(file_path)
        elif file_type == 'json':
            df_file = pd.read_xml(file_path)
        else:
            raise ValueError (f'unsupported file type: {file_type}')
        query=f"select * from {table_name}"
        df_db=pd.read_sql(query, db_connection)
        assert df_file.equals(df_db), f"Got Assertion: df_file '{file_path}' and df_db do not match" # this is 'AssertionError' - raise AssertionError("Got Assertion: df_file and df_db do not match")
    except Exception as e:
        logger.error(f"Test Failed during verify_Test_data_extraction_from_file_to_stage_table Due To: {e}")
        raise
def verify_Test_data_extraction_from_file_to_stage_table_On_Row_level(file_type,file_path,table_name,db_connection,test_case_name):
    try:
        print(f'{test_case_name}...')
        if file_type == 'csv':
            df_file=pd.read_csv(file_path)
        elif file_type == 'json':
            df_file = pd.read_json(file_path)
        elif file_type == 'json':
            df_file = pd.read_xml(file_path)
        else:
            raise ValueError (f'unsupported file type: {file_type}')
        query=f"select * from {table_name}"
        df_db=pd.read_sql(query, db_connection)

        # data missing in target
        data_missing_in_db=df_file[~df_file.apply(tuple,axis=1).isin(df_db.apply(tuple,axis=1))]
        data_missing_in_db.to_csv(f"C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\differences/data_missing_in_db_-{test_case_name}",index=False)
        assert data_missing_in_db.empty, f"Got Assertion - Data missing in DB:\n{data_missing_in_db}"

        #data extra in target
        data_extra_in_db=df_db[~df_db.apply(tuple,axis=1).isin(df_file.apply(tuple,axis=1))]
        data_extra_in_db.to_csv(f"C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\differences/data_extra_in_db_-{test_case_name}",index=False)
        assert data_extra_in_db.empty,f"Extra data found in DB:\n{data_extra_in_db}"
        # two assertion in 1 not good practises as 1 fail then 2nd is skipped.

    except Exception as e:
        logger.error(f"Test Failed during verify_Test_data_extraction_from_file_to_stage_table_On_Row_level Due To: {e}")
        raise


def verify_Test_data_transformation_from_DB_stage_table_to_transform_table(source_query,target_query,db_connection,test_case_name):
    try:
        df_source=pd.read_sql(source_query,db_connection)
        df_target=pd.read_sql(target_query,db_connection)

        data_missing_in_target=df_source[~df_source.apply(tuple,axis=1).isin(df_target.apply(tuple,axis=1))]
        data_missing_in_target.to_csv(f'differences/data_missing_in_target-{test_case_name}')

        data_extra_in_target=df_source[~df_source.apply(tuple,axis=1).isin(df_target.apply(tuple,axis=1))]
        data_extra_in_target.to_csv(f'differences/data_extra_in_target-{test_case_name}')

        assert df_source.equals(df_target), f'df_source and df_target do not match'
    except Exception as e:
        logger.error(f"Test Failed during verify_Test_data_transformation_from_DB_stage_table_to_transform_table Due To: {e}")
        raise


def verify_Test_data_duplicates_in_ODH_table(pk_column,table_name,db_connection,test_case_name):
    try:
        query=f"""
        SELECT {pk_column},COUNT(*) AS duplicate_count
        FROM {table_name}
        GROUP BY {pk_column}
        HAVING COUNT(*) > 1
        """
        duplicate_data=pd.read_sql(query,db_connection)
        if not duplicate_data.empty:
            duplicate_data.to_excel(f"differences/duplicate_data_in_{table_name}.csv",index=False)
        assert duplicate_data.empty,f"Duplicate data found in table '{table_name}'"
    except Exception as e:
        logger.error(f"Test Failed during {test_case_name} due to {e}")
        raise

    # Null validation for specific columns in a table
    # Null validation for single column of table
# def verify_NULL_in_ODH_table(column_name,table_name,db_connection):
#     try:
#         query=f"select * from {table_name} where {column_name} is null"
#         df_null=pd.read_sql(query,db_connection)
#
#         if not df_null.empty:
#             df_null.to_csv(f"differences/null_in_{table_name}_{column_name}.csv",index=False)
#         assert df_null.empty,f"Null values found in table '{table_name}' for column '{column_name}'"
#     except AssertionError:
#         raise
#     except Exception:
#         logger.exception(f"System failure during NULL validation for table {table_name}")
#         raise
    # use of exception over error is exception stamp message+traceback+line no and raise original exception(e)

def verify_NULL_in_ODH_table(column_name,table_name,db_connection):
    query=f"select * from {table_name} where {column_name} is null"
    df_null=pd.read_sql(query,db_connection)
    if not df_null.empty:
        df_null.to_csv(f"differences/null_in_{table_name}_{column_name}.csv",index=False)
    return df_null








