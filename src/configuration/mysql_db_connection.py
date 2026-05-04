import sqlalchemy, pymysql
from sqlalchemy import create_engine, text
from src.constants import MYSQL_URL_KEY
from src.constants import MYSQL_URL_KEY

def get_db_connection():
    try:
        engine = create_engine(MYSQL_URL_KEY)
        
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print(result.fetchone())

        print("Database connection successful.")
        return engine
        
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        return None

get_db_connection()