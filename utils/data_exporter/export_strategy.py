from abc import ABC, abstractmethod
from typing import Any, Dict, List


class ExportStrategy(ABC):
    """
    Abstract base class for export strategies.
    Defines the interface for exporting data.
    """

    def export(self, data: List[Dict[str, Any]], out_file_path: str) -> None:
        """
        Exports the given data to a specified file path.

        :param data: List of dictionaries containing the data to export.
        :param file_path: Path to the file where the data will be exported.
        """
        pass
