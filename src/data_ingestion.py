import os
import pandas as pd
from google.cloud import storage
from src.logger import get_logger
from src.custom_exception import CustomException
from config.paths_config import RAW_DIR, CONFIG_PATH
from utils.common_functions import read_yaml

logger = get_logger(__name__)


class DataIngestion:
    def __init__(self, config):
        self.config = config["data_ingestion"]
        self.bucket_name = self.config["bucket_name"]
        self.file_names = self.config["bucket_file_names"]

        os.makedirs(RAW_DIR, exist_ok=True)
        logger.info("Data Ingestion Initialized")

    def download_and_load_csvs(self):
        """Download CSVs from GCP bucket and load them into pandas DataFrames"""
        try:
            client = storage.Client()
            bucket = client.bucket(self.bucket_name)

            dataframes = {}

            for file_name in self.file_names:
                file_path = os.path.join(RAW_DIR, file_name)
                blob = bucket.blob(file_name)
                blob.download_to_filename(file_path)

                if file_name == "animelist.csv":
                    logger.info("Large file detected, only loading 5M rows")
                    df = pd.read_csv(file_path, nrows=5_000_000)
                    df.to_csv(file_path, index=False)  # save truncated file
                else:
                    logger.info(f"Downloading and loading {file_name}")
                    df = pd.read_csv(file_path)

                dataframes[file_name] = df
                logger.info(f"{file_name} downloaded and loaded successfully")

            return dataframes

        except Exception as e:
            logger.error("Error while downloading/loading data from GCP")
            raise CustomException("Failed to download/load data", e)

    def run(self):
        try:
            logger.info("Starting Data Ingestion Process....")
            dfs = self.download_and_load_csvs()
            logger.info("Data Ingestion Completed...")
            return dfs
        except CustomException as ce:
            logger.error(f"CustomException : {str(ce)}")
        finally:
            logger.info("Data Ingestion DONE...")


if __name__ == "__main__":
    data_ingestion = DataIngestion(read_yaml(CONFIG_PATH))
    dataframes = data_ingestion.run()

    # Example: Access one DataFrame
    if dataframes:
        print("animelist.csv preview:")
        print(dataframes["animelist.csv"].head())
