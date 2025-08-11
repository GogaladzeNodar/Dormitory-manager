import os
from typing import List, Dict, Any
from utils.data_loader.data_loading_strategies import (
    DataLoadingStrategy,
    JSONDataLoadingStrategy,
)


class DataLoader:
    """
    Class to handle data loading using the strategy pattern.
    """

    def __init__(self, base_path: str, strategy: DataLoadingStrategy = None):
        """
        Initializes the DataLoader with a specific loading strategy.
        """
        self.base_path = base_path
        self._strategy = strategy if strategy else JSONDataLoadingStrategy()

    def load_rooms_data(self, file_name: str) -> List[Dict[str, Any]]:
        """
        Loads room data from a JSON file.
        """
        file_path = os.path.join(self.base_path, file_name)
        return self._strategy.load_data(file_path)

    def load_students_data(self, file_name: str) -> List[Dict[str, Any]]:
        """
        Loads student data from a JSON file.
        """
        file_path = os.path.join(self.base_path, file_name)
        return self._strategy.load_data(file_path)

    def load_all_data(self) -> Dict[str, List[Dict[str, Any]]]:
        """
        Loads all data from the specified JSON files.
        """
        rooms = self.load_rooms_data("rooms.json")
        students = self.load_students_data("students.json")
        return {
            "rooms": rooms,
            "students": students,
        }
