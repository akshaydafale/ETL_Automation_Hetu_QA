import inspect
from test_script_library.conftest import *
from common_utilities.utilities import *
from logger.log_genrator import loggen

class Test_Data_Quality_Validation:
    logger = loggen()
    def test_case_13_Test_Data_Duplicate_Validation_for_fact_sales_table(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            self.logger.info(f'started test execution : {test_case_name}')
            verify_Test_data_duplicates_in_ODH_table('SALE_ID','FACT_SALES',db_connection,test_case_name)
            self.logger.info(f'PASSED:{test_case_name}')
        except Exception as e:
            self.logger.error(f"Got exception: {e}")
            raise
    def test_case_14_Test_Data_Duplicate_Validation_for_fact_inventory_table(self, db_connection):
        pass
    # ask chatgpt to use srarted and pass info statmnet better to use in here or utility

    # Null validation for specific columns in a table
    # Null validation for single column of table
    # def test_case_15_NULL_Validation_for_columns_in_fact_sales_table(self,db_connection):
    #     test_case_name=inspect.currentframe().f_code.co_name
    #     try:
    #
    #         self.logger.info(f"STARTgit ED : {test_case_name}")
    #         verify_NULL_in_ODH_table('SALE_ID','FACT_SALES',db_connection)
    #         self.logger.info(f"PASSED : {test_case_name}")
    #     except Exception as e:
    #         self.logger.exception(f"FAILED : {test_case_name} due to {e}")
    #         raise
        # Below error will stamp in log when got issue other than assertion
        # INFO - STARTED : test_case_15_NULL_Validation_for_columns_in_fact_sales_table
        # ERROR - System failure during NULL validation for table FACT_SALESS # this from utility exception block
        # Traceback...
        # ORA-00942...
        # ERROR - FAILED : test_case_15_NULL_Validation_for_columns_in_fact_sales_table due to ORA-00942...

    class Test_Data_Quality_Validation:
        logger = loggen()
        def test_case_15_NULL_validation_for_fact_sales_table(self, db_connection):
            test_case_name = inspect.currentframe().f_code.co_name
            self.logger.info(f"STARTED : {test_case_name}")
            columns = ['SALE_ID', 'PRODUCT_ID', 'STORE_ID', 'SALE_DATE']
            failed_columns = []
            try:
                for column in columns:
                    df_null = verify_NULL_in_ODH_table(column,'FACT_SALES',db_connection)
                    if not df_null.empty:
                        failed_columns.append(column)
                assert not failed_columns, f"NULL values found in columns : {failed_columns}"
                self.logger.info(f"PASSED : {test_case_name}")
            except Exception as e:
                self.logger.exception(f"FAILED : {test_case_name} due to {e}")
                raise















