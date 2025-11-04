import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from src.formatters import JsonFormatter, XmlFormatter, get_formatter


class TestFormatters(unittest.TestCase):

    def setUp(self):
        self.sample_data = [
            ('Room101', 4),
            ('Room102', 3)
        ]
        self.headers = ['room_name', 'students_count']
        self.json_formatter = JsonFormatter()
        self.xml_formatter = XmlFormatter()

    def test_json_formatter(self):
        """Test JSON formatter output"""
        result = self.json_formatter.format(self.sample_data, self.headers)

        self.assertIsInstance(result, str)
        self.assertIn('Room101', result)
        self.assertIn('students_count', result)

        # Test valid JSON
        import json
        parsed = json.loads(result)
        self.assertEqual(len(parsed), 2)
        self.assertEqual(parsed[0]['room_name'], 'Room101')

    def test_xml_formatter(self):
        """Test XML formatter output"""
        result = self.xml_formatter.format(self.sample_data, self.headers)

        self.assertIsInstance(result, str)
        self.assertIn('<room_name>Room101</room_name>', result)
        self.assertIn('<result>', result)
        self.assertIn('<item>', result)

    def test_get_formatter_json(self):
        """Test get_formatter for JSON type"""
        formatter = get_formatter('json')
        self.assertIsInstance(formatter, JsonFormatter)

    def test_get_formatter_xml(self):
        """Test get_formatter for XML type"""
        formatter = get_formatter('xml')
        self.assertIsInstance(formatter, XmlFormatter)

    def test_get_formatter_invalid(self):
        """Test get_formatter with invalid type"""
        with self.assertRaises(Exception):
            get_formatter('invalid')


if __name__ == '__main__':
    unittest.main()