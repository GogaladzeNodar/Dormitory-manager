from utils.db_connection.db_connector import DBConnector
from dotenv import load_dotenv
import os

load_dotenv()


def main():
    db_connector = DBConnector(os.getenv("DB_TYPE", "mysql"))

    try:
        connection = db_connector.get_connection()
        if connection:
            print("Connection successful!")
        else:
            print("Failed to get database connection.")

    finally:
        db_connector.close_connection()


if __name__ == "__main__":
    main()
