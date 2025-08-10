from utils.db_connection.db_strategies import MySQLStrategy


class DBConnectorFactory:
    """
    Factory class for creating database connector strategies.
    """

    @staticmethod
    def get_db_strategy(db_type: str):
        """
        Returns the appropriate database strategy based on the db_type.
        """

        if db_type == "mysql":
            return MySQLStrategy()
        else:
            raise ValueError(f"Unsupported database type: {db_type}")
