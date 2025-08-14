from typing import List, Dict, Any
from utils.data_loader.data_loader import DataLoader
from utils.data_combiner.combiner import DataCombiner
from utils.data_exporter.export_factory import ExportFactory
import sys


def process_students_and_rooms_data(
    rooms_file: str, students_file: str, output_format: str, output_file: str
):
    loaded_data = load_data(rooms_file, students_file)
    rooms_data = loaded_data["rooms"]
    students_data = loaded_data["students"]

    combined_data = combine_data(rooms_data, students_data)

    export_data(combined_data, output_format, output_file)


def load_data(rooms_file: str, students_file: str) -> Dict[str, List[Dict[str, Any]]]:
    try:
        rooms_data = DataLoader.load_data_from_file(rooms_file)
        students_data = DataLoader.load_data_from_file(students_file)
        if not rooms_data or not students_data:
            raise ValueError("Rooms or students data is empty.")
        return {"rooms": rooms_data, "students": students_data}
    except (FileNotFoundError, ValueError, Exception) as e:
        raise RuntimeError(f"Error loading data: {e}", file=sys.stderr)
        sys.exit(1)


def combine_data(
    rooms_data: List[Dict[str, Any]], students_data: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:

    data_combiner = DataCombiner()

    try:
        combined_data = data_combiner.combine_data(rooms_data, students_data)
        return combined_data
    except Exception as e:
        raise RuntimeError(f"Error combining data: {e}", file=sys.stderr)
        sys.exit(1)


def export_data(
    combined_data: List[Dict[str, Any]], output_format: str, output_file: str
):
    try:
        exporter = ExportFactory.get_exporter(output_format)
        exporter.export(combined_data, output_file)
    except ValueError as e:
        print(f"error to choose export format: {e}", file=sys.stderr)
        sys.exit(1)
    except (IOError, Exception) as e:
        print(f"Error exporting data: {e}", file=sys.stderr)
        sys.exit(1)
