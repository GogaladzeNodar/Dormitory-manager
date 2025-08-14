from lxml import etree as ET
from typing import List, Dict, Any
from utils.data_exporter.export_strategy import ExportStrategy


class XmlExporter(ExportStrategy):
    """
    Concrete implementation of ExportStrategy for exporting data to XML format.
    """

    def export(self, data: List[Dict[str, Any]], out_file_path: str) -> None:
        root = ET.Element("students_rooms")

        for item in data:
            room_part = ET.SubElement(root, "room")
            room_part.set("id", str(item["id"]))

            name_part = ET.SubElement(room_part, "name")
            name_part.text = item["name"]

            students_part = ET.SubElement(room_part, "students")
            for student in item.get("students", []):
                student_elem = ET.SubElement(students_part, "students")
                student_elem.set("id", str(student["id"]))

                student_name = ET.SubElement(student_elem, "name")
                student_name.text = student["name"]

                student_birth_date = ET.SubElement(student_elem, "birthday")
                student_birth_date.text = student["birthday"]

                student_sex = ET.SubElement(student_elem, "sex")
                student_sex.text = student["sex"]

        try:
            tree = ET.ElementTree(root)
            tree.write(
                out_file_path, pretty_print=True, encoding="utf-8", xml_declaration=True
            )
            print(f"Data successfully exported to {out_file_path}")
        except IOError as e:
            raise IOError(f"Failed to write to file {out_file_path}: {e}")
        except Exception as e:
            raise Exception(f"An error occurred while exporting data to XML: {e}")
