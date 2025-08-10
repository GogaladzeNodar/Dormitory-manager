import json
import os
from abc import ABC, abstractmethod
from typing import List, Dict, Any


class DataLoadingStrategy(ABC):
    """Abstract base class for data loading strategies."""

    @abstractmethod
    def load_data(self, file_path: str) -> List[Dict[str, Any]]:
        pass


class JSONDataLoadingStrategy(DataLoadingStrategy):
    """Concrete strategy for loading data from JSON files."""

    def load_data(self, file_path: str) -> List[Dict[str, Any]]:
        """Load data from a JSON file."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON from {file_path}: {e}")
            return []
        except Exception as e:
            print(f"An error occurred while loading data from {file_path}: {e}")
            return []
