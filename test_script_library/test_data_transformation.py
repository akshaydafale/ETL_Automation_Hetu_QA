
import inspect
from test_script_library.conftest import *
from common_utilities.utilities import *
from logger.log_genrator import loggen

class Test_Data_Transformation:
    logger=loggen()
    # Test cases to validate data transformation form db stage table to target table
    def test_case_09_data_transformation_from_DB_stg_sales_table_to_filter_sales_table(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            self.logger.info(f'started test execution : {test_case_name}')
            source_query='''select * from stg_sales where sale_date>to_date('2025-04-05','yyyy-mm-dd')'''
            target_query='''select * from filter_sales'''
            verify_Test_data_transformation_from_DB_stage_table_to_transform_table(source_query,target_query,db_connection, test_case_name)
        except Exception as e:
            self.logger.error(f'Got Exception while test_data_transformation_from_DB_stg_sales_table_to_filter_sales_table: ',e)
            raise




























