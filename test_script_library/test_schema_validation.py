
import inspect
from test_script_library.conftest import *
from common_utilities.utilities import *
from logger.log_genrator import loggen

class Test_schema_validation:
    logger = loggen()
    def test_case_10_schema_validation_for_table_name(self, db_connection):
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            self.logger.info(f'started test execution : {test_case_name}')
            expected_table=['FACT_SALES']
            query='''SELECT table_name FROM user_tables'''
            df=pd.read_sql(query, db_connection)
            df.columns = df.columns.str.upper()
            actual_table = df['TABLE_NAME'].to_list()
            missing_table=[]
            for i in expected_table:
                if i.upper() not in actual_table:
                    missing_table.append(i)
            assert len(missing_table)==0,f"FAIL Schema validation for table names - following table does not exist {missing_table}"
        except Exception as e:
            self.logger.error(f"Got exception: {e}")
            raise

    # test cases of column name validation for each table
    def test_case_11_schema_validation_for_column_name_in_table_fact_sales(self, db_connection):
        # we can create single test case in utility for validation of columns of multiple tables
        try:
            test_case_name=inspect.currentframe().f_code.co_name
            self.logger.info(f'started test execution : {test_case_name}')
            expected_columns=['SALE_ID','PRODUCT_ID','STORE_ID','QUANTITY_SOLD','SALE_DATE','PRICE','SUPPLIER_ID']
            query="SELECT column_name FROM user_tab_columns WHERE table_name = 'FACT_SALES'"
            df=pd.read_sql(query, db_connection)
            df.columns=df.columns.str.upper()
            actual_columns=df['COLUMN_NAME'].to_list()
            print(actual_columns)
            ## NOTE: pd.read_sql(query, db_connection) always return DF and DF has no to_list()
            missing_columns_fact_sales=[]
            for i in expected_columns:
                if i.upper() not in actual_columns:
                    missing_columns_fact_sales.append(i)
            assert len(missing_columns_fact_sales)==0,f"Schema validation fail for column name for table-'fact_sales' : {missing_columns_fact_sales}  "
        except Exception as e:
            self.logger.error(f"Test Failed during test_schema_validation_for_column_name_in_table_fact_sales Due To: {e}")
            raise

    # test cases of column datatype validation for each table
    def test_case_12_schema_validation_for_column_datatype_in_table_fact_sales(self, db_connection):
        pass









