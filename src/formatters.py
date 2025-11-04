import json
import xml.etree.ElementTree as ET

from loguru import logger


class JsonFormatter:
    def format(self, data, headers):
        logger.debug("Форматирование записей в JSON")
        result_list = [dict(zip(headers, row)) for row in data]
        result = json.dumps(result_list, indent=4, ensure_ascii=False)
        logger.debug("JSON Форматирование завершено")
        return result


class XmlFormatter:
    def format(self, data, headers):
        logger.debug("Форматирование записей в XML")
        root = ET.Element("result")
        for row in data:
            item = ET.SubElement(root, "item")
            for header, value in zip(headers, row):
                child = ET.SubElement(item, header)
                child.text = str(value)
        logger.debug("XML Форматирование завершено")
        return ET.tostring(root, encoding="unicode")


def get_formatter(format_type):
    logger.debug("Получение типа форматтера")
    if format_type == "json":
        return JsonFormatter()
    if format_type == "xml":
        return XmlFormatter()
    else:
        logger.warning("Неизвестный тип форматтера")
        raise ValueError(f"Unknown format type: {format_type}")
