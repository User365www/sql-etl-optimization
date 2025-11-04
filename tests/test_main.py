import unittest
from unittest.mock import Mock, patch

from src.main import main, save_results


class TestMain(unittest.TestCase):
    # Убедитесь, что ваши декораторы @patch соответствуют аргументам функции
    # Например:
    @patch("src.main.get_formatter")
    @patch("src.main.argparse.ArgumentParser.parse_args")
    @patch("src.main.DataLoader")
    @patch("src.main.DormitoryRepository")
    @patch("src.main.DatabaseManager")
    def test_main_query_1(
        self,
        mock_db_manager,
        mock_repository,
        mock_data_loader,
        mock_parse_args,
        mock_get_formatter,
    ):
        """Test main function with query 1"""
        # --- Секция 1: Настройка моков (Arrange) ---

        mock_args = Mock()
        mock_args.query_index = 1
        mock_args.format = "json"

        # ИЗМЕНЕНИЕ 1: Самая важная правка.
        # Ваш main() код, скорее всего, проверяет "if args.students and args.rooms:".
        # Если они None, код с вызовом репозитория не выполняется.
        # Задаем им строковые значения, чтобы пройти эту проверку.
        mock_args.students = "path/to/students.json"
        mock_args.rooms = "path/to/rooms.json"

        mock_parse_args.return_value = mock_args

        # Настраиваем, что должен вернуть метод репозитория
        mock_repository.return_value.get_rooms_with_student_count.return_value = [
            ["Room101", 4]
        ]

        # Настраиваем мок для форматера
        mock_formatter = Mock()
        mock_formatter.format.return_value = "formatted_data"
        mock_get_formatter.return_value = mock_formatter

        # --- Секция 2: Вызов тестируемой функции (Act) ---

        # Мокаем файловые операции и вызываем main() ОДИН раз
        with patch("builtins.open", unittest.mock.mock_open()):
            main()

        # --- Секция 3: Проверка результатов (Assert) ---

        # ИЗМЕНЕНИЕ 2: Удален весь дублирующийся код и повторные вызовы.
        # Теперь проверяем, что нужные методы были вызваны.
        mock_repository.return_value.get_rooms_with_student_count.assert_called_once()
        mock_formatter.format.assert_called_once()

    @patch("builtins.open", unittest.mock.mock_open())
    def test_save_results(self):
        """Test save_results function"""
        test_data = "test data"
        test_filename = "test_output.json"

        save_results(test_data, test_filename)

        # Verify file was opened and written to
        import builtins

        builtins.open.assert_called_once_with(
            f"results/{test_filename}", "w", encoding="utf-8"
        )


if __name__ == "__main__":
    unittest.main()
