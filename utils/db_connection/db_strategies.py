import os
import mysql.connector
from abc import ABC, abstractmethod


class DBStrategy(ABC):
    """Abstract base class for database strategies."""

    @abstractmethod
    def connect(self):
        """Connect to the database."""
        pass


class MySQLStrategy(DBStrategy):
    """Concrete strategy for MySQL database connection."""

    def connect(self):
        """Connect to the MySQL database."""
        try:
            conn = mysql.connector.connect(
                host=os.getenv("MYSQL_HOST", "localhost"),
                user=os.getenv("MYSQL_USER", "root"),
                password=os.getenv("MYSQL_PASSWORD", ""),
                database=os.getenv("MYSQL_DATABASE", "test_db"),
            )
            print("Connected to MYSQL database successfully.")
            return conn
        except mysql.connector.Error as err:
            print(f"Error connecting to MYSQL Database: {err}")
            return
