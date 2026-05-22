import inspect

import pytest
import pandas as pd
#database connection
import pandas as pd
import oracledb
from test_script_library.conftest import *
from common_utilities.utilities import *
from logger.log_genrator import loggen

class Test_Data_Extraction:
    logger=loggen()
    # Test cases to validate data extraction form file to stage table
    def test_case_01_data_extraction_from_sales_file_to_stage(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table('csv','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\sales_data.csv','stg_sales',db_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_sales_file_to_stage: ',e)
            raise

    def test_case_02_data_extraction_from_product_file_to_stage(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table('csv','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\product_data.csv','stg_product',db_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_product_file_to_stage: ',e)
            raise
    def test_case_03_data_extraction_from_supplier_file_to_stage(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table('json','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\supplier_data.json','stg_supplier',db_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_supplier_file_to_stage: ',e)
            raise

    def test_case_04_data_extraction_from_inventory_file_to_stage(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table('xml','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\inventory_data.xml','stg_inventory',db_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_inventory_file_to_stage: ',e)
            raise

    # test cases for row level validation from file to stage table
    def test_case_05_data_extraction_from_sales_file_to_stage_Row_level(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table_On_Row_level('csv','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\sales_data.csv','stg_sales',db_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_sales_file_to_stage_Row_level: ',e)
            raise

    def test_case_06_data_extraction_from_product_file_to_stage_Row_level(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table_On_Row_level('csv','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\product_data.csv','stg_product',oracle_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_product_file_to_stage_Row_level: ',e)
            raise

    def test_case_07_data_extraction_from_supplier_file_to_stage_Row_level(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table_On_Row_level('json','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\supplier_data.json','stg_supplier',oracle_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_supplier_file_to_stage_Row_level: ',e)
            raise

    def test_case_08_data_extraction_from_inventory_file_to_stage_Row_level(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            logger.info(f'started test execution - {test_case_name}...')
            verify_Test_data_extraction_from_file_to_stage_table_On_Row_level('xml','C:\\Users\\AKSHAY DAFALE\\ETL_Automation_Hetu_QA\\test_data\\inventory_data.xml','stg_inventory',oracle_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_extraction_from_inventory_file_to_stage_Row_level: ',e)
            raise
































