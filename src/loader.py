import json
from typing import List, Dict, Any

from loguru import logger
from psycopg2.extras import execute_values

from .migrations import DatabaseMigrator
from .sql_queries import INSERT_ROOMS_QUERY, INSERT_STUDENTS_QUERY

class DataLoader:
    def __init__(self, db_manager: Any) -> None:
        logger.info("Инициализация DataLoader")
        self._db_manager = db_manager
        self._migrator = DatabaseMigrator(self._db_manager)

    def _load_json_data(self, file_path: str) -> List[Dict[str, Any]]:
        try:
            logger.debug(f"Загрузка данных из файла: {file_path}")
            with open(file_path, "r", encoding="utf-8") as f:
                result = json.load(f)
                logger.info(f"Успешно загружено {len(result)} записей из {file_path}")
                return result

        except FileNotFoundError:
            logger.error(f"Файл не найден: {file_path}")
            raise FileNotFoundError(file_path)
        except Exception as e:
            logger.error(f"Ошибка при загрузке данных из {file_path}: {e}")
            raise

    def insert_data(self, rooms_path: str, students_path: str) -> None:
        self._migrator.create_tables()
        logger.info(
            f"Начало загрузки данных: rooms={rooms_path}, students={students_path}"
        )
        rooms_data = self._load_json_data(rooms_path)
        student_data = self._load_json_data(students_path)

        if not rooms_data or not student_data:
            logger.warning("Один из файлов данных пуст")
            return

        with self._db_manager.get_connection() as conn:
            with conn.cursor() as cursor:
                try:
                    logger.debug("Подготовка данных комнат для вставки")
                    rooms_to_insert = [(room["id"], room["name"]) for room in rooms_data]
                    execute_values(cursor, INSERT_ROOMS_QUERY, rooms_to_insert)
                    logger.info(
                        f"Вставлено {len(rooms_to_insert)} записей в таблицу rooms"
                    )

                    logger.debug("Подготовка данных студентов для вставки")
                    students_to_insert = [
                        (s["birthday"], s["id"], s["name"], s["room"], s["sex"])
                        for s in student_data
                    ]
                    execute_values(cursor, INSERT_STUDENTS_QUERY, students_to_insert)
                    logger.info(
                        f"Вставлено {len(students_to_insert)} записей в таблицу students"
                    )
                    conn.commit()
                    logger.info("Данные успешно загружены в базу данных")

                except Exception as e:
                    logger.error(f"Ошибка при вставке данных: {e}")
                    conn.rollback()
                    logger.info("Откат транзакции выполнен")
                    raise
