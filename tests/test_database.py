import os
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.append(
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
)
from src.database import DatabaseManager


class TestDatabaseManager(unittest.TestCase):
    @patch("database.psycopg2.connect")
    def test_connect_success(self, mock_connect):
        """Test successful database connection"""
        mock_connection = Mock()
        mock_connect.return_value = mock_connection

        db_manager = DatabaseManager()
        db_manager._connect()

        mock_connect.assert_called_once_with(**db_manager._db_config)
        self.assertEqual(db_manager._connection, mock_connection)

    @patch("database.psycopg2.connect")
    def test_connect_failure(self, mock_connect):
        """Test database connection failure"""
        mock_connect.side_effect = Exception("Connection failed")

        db_manager = DatabaseManager()

        with self.assertRaises(Exception):
            db_manager._connect()

    def test_disconnect(self):
        """Test database disconnection"""
        mock_connection = Mock()
        mock_connection.closed = False

        db_manager = DatabaseManager()
        db_manager._connection = mock_connection
        db_manager._disconnect()

        mock_connection.close.assert_called_once()

    def test_disconnect_no_connection(self):
        """Test disconnection when no connection exists"""
        db_manager = DatabaseManager()
        db_manager._connection = None

        # Should not raise an exception
        db_manager._disconnect()

    @patch.object(DatabaseManager, "_connect")
    @patch.object(DatabaseManager, "_disconnect")
    def test_get_connection_context_manager(self, mock_disconnect, mock_connect):
        """Test connection context manager"""
        mock_connection = Mock()
        db_manager = DatabaseManager()
        db_manager._connection = mock_connection

        with db_manager.get_connection() as conn:
            mock_connect.assert_called_once()
            self.assertEqual(conn, mock_connection)

        mock_disconnect.assert_called_once()


if __name__ == "__main__":
    unittest.main()
