import os
import sys
import unittest
from unittest.mock import Mock

sys.path.append(
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
)

from src.repository import DormitoryRepository


class TestDormitoryRepository(unittest.TestCase):
    def setUp(self):
        self.mock_db_manager = Mock()
        self.mock_cursor = Mock()
        self.mock_connection = Mock()

        # Mock the context manager behavior
        self.mock_db_manager.get_connection.return_value.__enter__ = Mock(
            return_value=self.mock_connection
        )
        self.mock_db_manager.get_connection.return_value.__exit__ = Mock(
            return_value=None
        )
        self.mock_connection.cursor.return_value.__enter__ = Mock(
            return_value=self.mock_cursor
        )
        self.mock_connection.cursor.return_value.__exit__ = Mock(return_value=None)

        self.repository = DormitoryRepository(self.mock_db_manager)

    def test_get_rooms_with_student_count(self):
        """Test room count query"""
        expected_data = [("Room101", 4), ("Room102", 3)]
        self.mock_cursor.fetchall.return_value = expected_data

        result = self.repository.get_rooms_with_student_count()

        self.mock_cursor.execute.assert_called_once()
        self.assertEqual(result, expected_data)

    def test_get_top5_rooms_smallest_avg_age(self):
        """Test average age query"""
        expected_data = [("Room101", 20), ("Room102", 21)]
        self.mock_cursor.fetchall.return_value = expected_data

        result = self.repository.get_top5_rooms_smallest_avg_age()

        self.mock_cursor.execute.assert_called_once()
        self.assertEqual(result, expected_data)

    def test_get_top5_rooms_largest_age_diff(self):
        """Test age difference query"""
        expected_data = [("Room101", 100), ("Room102", 80)]
        self.mock_cursor.fetchall.return_value = expected_data

        result = self.repository.get_top5_rooms_largest_age_diff()

        self.mock_cursor.execute.assert_called_once()
        self.assertEqual(result, expected_data)

    def test_get_rooms_with_mixed_sex(self):
        """Test mixed sex rooms query"""
        expected_data = [("Room101",), ("Room102",)]
        self.mock_cursor.fetchall.return_value = expected_data

        result = self.repository.get_rooms_with_mixed_sex()

        self.mock_cursor.execute.assert_called_once()
        self.assertEqual(result, expected_data)


if __name__ == "__main__":
    unittest.main()
