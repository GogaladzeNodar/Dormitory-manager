from typing import List, Dict, Any
import json
from utils.data_exporter.export_strategy import ExportStrategy


class JsonExporter(ExportStrategy):
    """
    Concrete implementation of ExportStrategy for exporting data to JSON format.
    """

    def export(self, data: List[Dict[str, Any]], out_file_path: str) -> None:

        try:
            with open(out_file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            print(f"Data successfully exported to {out_file_path}")
        except IOError as e:
            raise IOError(f"Failed to write to file {out_file_path}: {e}")
        except Exception as e:
            raise Exception(f"An error occurred while exporting data to JSON: {e}")
