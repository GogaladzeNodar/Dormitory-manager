from utils.db_connection.db_connector_factory import DBConnectorFactory


class DBConnector:
    """
    Class to handle database connections using the factory pattern.
    """

    def __init__(self, db_type: str):
        """
        Initializes the DBConnector with a specific database type.
        """
        self.db_type = db_type
        self._strategy = DBConnectorFactory.get_db_strategy(db_type)
        self._connection = None

    def get_connection(self):
        """
        Returns a database connection using the specified strategy.
        """
        if not self._connection or not self._connection.is_connected():
            self._connection = self._strategy.connect()
        return self._connection

    def close_connection(self):
        """
        Closes the database connection if it exists.
        """
        if self._connection and self._connection.is_connected():
            self._connection.close()
            print("Database connection closed.")
        else:
            print("No active database connection to close.")
