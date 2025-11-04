import os
import sys
import unittest
from unittest.mock import Mock

sys.path.append(
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
)

from src.migrations import DatabaseMigrator


class TestDatabaseMigrator(unittest.TestCase):
    def setUp(self):
        self.mock_db_manager = Mock()
        self.migrator = DatabaseMigrator(self.mock_db_manager)

    def test_create_tables(self):
        """Test table creation"""
        # Mock database connection
        mock_cursor = Mock()
        mock_connection = Mock()
        mock_connection.cursor.return_value.__enter__ = Mock(return_value=mock_cursor)
        mock_connection.cursor.return_value.__exit__ = Mock(return_value=None)
        self.mock_db_manager.get_connection.return_value.__enter__ = Mock(
            return_value=mock_connection
        )
        self.mock_db_manager.get_connection.return_value.__exit__ = Mock(
            return_value=None
        )

        self.migrator.create_tables()

        # Verify connection was used
        self.mock_db_manager.get_connection.assert_called_once()

        # Verify tables and indexes were created
        self.assertGreater(mock_cursor.execute.call_count, 0)
        mock_connection.commit.assert_called_once()

    def test_create_tables_exception(self):
        """Test table creation with exception"""
        # Mock database connection with error
        mock_connection = Mock()
        mock_connection.cursor.side_effect = Exception("DB error")
        self.mock_db_manager.get_connection.return_value.__enter__ = Mock(
            return_value=mock_connection
        )
        self.mock_db_manager.get_connection.return_value.__exit__ = Mock(
            return_value=None
        )

        with self.assertRaises(Exception):
            self.migrator.create_tables()


if __name__ == "__main__":
    unittest.main()
