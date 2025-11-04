import unittest
import sys
import os
from unittest.mock import Mock, patch, MagicMock
import json


from src.loader import DataLoader


class TestDataLoader(unittest.TestCase):

    def setUp(self):
        self.mock_db_manager = MagicMock()

    @patch('builtins.open')
    @patch('json.load')
    def test_load_json_data_success(self, mock_json_load, mock_open):
        loader = DataLoader(self.mock_db_manager)

        """Test successful JSON data loading"""
        test_data = [{'id': 1, 'name': 'Room101'}]
        mock_json_load.return_value = test_data

        result = loader._load_json_data('test_path.json')

        mock_open.assert_called_once_with('test_path.json', 'r', encoding='utf-8')
        self.assertEqual(result, test_data)

    @patch('builtins.open')
    def test_load_json_data_file_not_found(self, mock_open):
        loader = DataLoader(self.mock_db_manager)

        """Test JSON loading with missing file"""
        mock_open.side_effect = FileNotFoundError

        with self.assertRaises(FileNotFoundError):
            loader._load_json_data('nonexistent.json')

    @patch('src.loader.DatabaseMigrator')
    @patch.object(DataLoader, '_load_json_data')
    @patch('src.loader.execute_values')
    def test_insert_data(self, mock_execute_values, mock_load_json, mock_DatabaseMigrator):
        loader = DataLoader(self.mock_db_manager)
        rooms_data = [{'id': 1, 'name': 'Room101'}]
        students_data = [
            {'id': 1, 'name': 'John', 'birthday': '2000-01-01', 'room': 1, 'sex': 'M'}
        ]
        mock_load_json.side_effect = [rooms_data, students_data]
        loader.insert_data(rooms_path='rooms.json', students_path='students.json')
        mock_DatabaseMigrator.return_value.create_tables.assert_called_once()
        self.assertEqual(mock_load_json.call_count, 2)
        self.assertEqual(mock_execute_values.call_count, 2)


if __name__ == '__main__':
    unittest.main()