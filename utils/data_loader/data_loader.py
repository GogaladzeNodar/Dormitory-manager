import os
import json
from typing import List, Dict, Any


class DataLoader:
    """
    DataLoader is responsible for loading and processing data from JSON files.
    """

    @staticmethod
    def load_data_from_file(file_path: str) -> List[Dict[str, Any]]:
        """
        Loads data from a JSON file.

        :param file_path: Path to the JSON file.
        :return: List of dictionaries containing the data.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File '{file_path}' does not exist.")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                if not isinstance(data, list):
                    raise ValueError(f"Data in '{file_path}' is not a list.")
                return data
        except json.JSONDecodeError as e:
            raise ValueError(f"Error decoding JSON from '{file_path}': {e}")
        except Exception as e:
            raise RuntimeError(
                f"An error occurred while loading data from '{file_path}': {e}"
            )


# here i think to divide loader will be good
# like this - def load_rooms_data() and def load_students_data()
# if in future we have different data structure for rooms and students
# and they need different processing
# but for now, we can keep it simple
