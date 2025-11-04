# run_tests.py
import unittest
import sys
import os


def run_all_tests():
    """Run all unit tests"""
    # Добавляем src в путь для импорта
    # sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))

    loader = unittest.TestLoader()
    start_dir = '.'
    suite = loader.discover(start_dir, pattern='test_*.py')

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)