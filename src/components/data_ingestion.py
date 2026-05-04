import os
import sys

from pandas import DataFrame
from sklearn.model_selection import train_test_split

from src.entity.config_entity import DataIngestionConfig
from src.entity.artifact_entity import DataIngestionArtifact
from src.exception import MyException
from src.logger import logging
from src.data_access.proj1_data import get_db_connection,load_data_from_mysql

class DataIngestion:
    def __init__(self,data_ingestion_config:DataIngestionConfig = DataIngestionConfig()):
        try:
            self.data_config = data_ingestion_config
        except Exception as e:
            raise MyException(e)
        
    def export_data_into_feature_store(self)->DataFrame:
        try:
            logging.info(f"exporting data from mysql")
            data = load_data_from_mysql()
            logging.info(f"exported data from mysql successfully into dataframe")
            feature_store_file_path = self.data_config.feature_store_file_path
            dir_path  = os.path.dirname(feature_store_file_path)
            os.makedirs(dir_path,exist_ok=True)
            logging.info(f"saving exported data intop feature store file path : {feature_store_file_path}")
            data.to_csv(feature_store_file_path,index=False,header=True)
            return data
        except Exception as e:
            raise MyException(e,sys)
    
    def split_data_as_train_test(self,df:DataFrame)->None:
        logging.info(f"train test split initiated with")
        try:
            train_set,test_set = train_test_split(df,test_size=self.data_config.train_test_split_ratio,random_state=42)
            logging.info(f"train test split completed successfully")
            logging.info(f"saving train and test data into file path")
            os.makedirs(self.data_config.data_ingestion_dir,exist_ok=True)
            os.makedirs(os.path.dirname(self.data_config.training_file_path),exist_ok=True)
            os.makedirs(os.path.dirname(self.data_config.testing_file_path),exist_ok=True)
            train_set.to_csv(self.data_config.training_file_path,index=False,header=True)
            test_set.to_csv(self.data_config.testing_file_path,index=False,header=True)
            logging.info(f"train and test data saved successfully into file path")
        except Exception as e:
            raise MyException(e,sys) from e
    def initiate_data_ingestion(self)->DataIngestionArtifact:
        try:
            logging.info(f"data ingestion method started")
            df = self.export_data_into_feature_store()
            self.split_data_as_train_test(df)
            data_ingestion_artifact = DataIngestionArtifact(trained_file_path=self.data_config.training_file_path,
                                                            test_file_path=self.data_config.testing_file_path)
            logging.info(f"data ingestion completed successfully and data ingestion artifact : {data_ingestion_artifact}")
            return data_ingestion_artifact
        except Exception as e:
            raise MyException(e,sys) from e