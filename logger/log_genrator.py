
import logging
import os

def loggen():
    log_path = r"C:\Users\AKSHAY DAFALE\ETL_Automation_Hetu_QA\logs"
    if not os.path.exists(log_path):
        os.makedirs(log_path)
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    # Prevent duplicate handlers
    if not logger.handlers:
        file_handler = logging.FileHandler(rf"{log_path}\etl_automation.log")
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    return logger












