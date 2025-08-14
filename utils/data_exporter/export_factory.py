from utils.data_exporter.export_strategy import ExportStrategy
from utils.data_exporter.json_exporter import JsonExporter
from utils.data_exporter.xml_exporter import XmlExporter


class ExportFactory:

    exporter_map = {"json": JsonExporter, "xml": XmlExporter}

    @staticmethod
    def get_exporter(export_format: str) -> ExportStrategy:
        """
        Factory method to get the appropriate exporter based on the export format.
        """
        exporter_class = ExportFactory.exporter_map.get(export_format.lower())
        if not exporter_class:
            raise ValueError(f"Unsupported export format: {export_format}")
        return exporter_class()
