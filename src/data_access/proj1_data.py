import pandas as pd
from src.constants import MYSQL_URL_KEY
from src.configuration.mysql_db_connection import get_db_connection

def load_data_from_mysql():
    """
    This function loads data from a MySQL database using the connection provided by get_db_connection.
    It executes a SQL query to retrieve all records from the specified table and returns the data as a pandas DataFrame.
    """
    try:
        # Get the database engine
        engine = get_db_connection()
        
        if engine is None:
            raise Exception("Failed to establish database connection.")
        
        # Define the SQL query to retrieve data
        query = "SELECT * FROM insurance_data"  
        # Load data into a pandas DataFrame
        df = pd.read_sql(query, con=engine)
        
        return df
    except Exception as e:
        print(f"Error loading data from MySQL: {e}")
        return None
    