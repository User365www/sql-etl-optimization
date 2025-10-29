import json
from psycopg2.extras import execute_values
from loguru import logger
from migrations import DatabaseMigrator


class DataLoader:
    def __init__(self, db_manager):
        logger.info('Инициализация DataLoader')
        self._db_manager = db_manager
        self._migrator = DatabaseMigrator(self._db_manager)

    def _load_json_data(self, file_path):
        try:
            logger.debug(f'Загрузка данных из файла: {file_path}')
            with open(file_path, 'r', encoding='utf-8') as f:
                result = json.load(f)
                logger.info(f'Успешно загружено {len(result)} записей из {file_path}')
                return result

        except FileNotFoundError:
            logger.error(f"Файл не найден: {file_path}")
            raise FileNotFoundError(file_path)
        except Exception as e:
            logger.error(f"Ошибка при загрузке данных из {file_path}: {e}")
            raise

    def insert_data(self, rooms_path, students_path):
        self._migrator.create_tables()
        logger.info(f"Начало загрузки данных: rooms={rooms_path}, students={students_path}")
        rooms_data = self._load_json_data(rooms_path)
        student_data = self._load_json_data(students_path)

        if not rooms_data or not student_data:
            logger.warning("Один из файлов данных пуст")
            return

        with self._db_manager.get_connection() as conn:
            with conn.cursor() as cursor:
                try:
                    logger.debug("Подготовка данных комнат для вставки")
                    rooms_to_insert = [(room['id'], room['name']) for room in rooms_data]
                    insert_rooms_query = 'INSERT INTO rooms (id, name) VALUES %s ON CONFLICT (id) DO NOTHING'
                    execute_values(cursor, insert_rooms_query, rooms_to_insert)
                    logger.info(f"Вставлено {len(rooms_to_insert)} записей в таблицу rooms")

                    logger.debug("Подготовка данных студентов для вставки")
                    students_to_insert = [(s['birthday'], s['id'], s['name'], s['room'], s['sex']) for s in student_data]
                    insert_students_query = 'INSERT INTO students (birthday, id, name, room_id, sex) VALUES %s ON CONFLICT (id) DO NOTHING'
                    execute_values(cursor, insert_students_query, students_to_insert)
                    logger.info(f"Вставлено {len(students_to_insert)} записей в таблицу students")
                    conn.commit()
                    logger.info("Данные успешно загружены в базу данных")


                except Exception as e:
                    logger.error(f"Ошибка при вставке данных: {e}")
                    conn.rollback()
                    logger.info("Откат транзакции выполнен")
                    raise
















# import json
# import psycopg2
# from psycopg2.extras import execute_values
#
#
# def load_json_data(file_path):
#     try:
#         with open(file_path, 'r', encoding='utf-8') as f:
#             return json.load(f)
#     except FileNotFoundError:
#         print(f"Ошибка: файл не найден по пути {file_path}")
#         return None
#     except json.JSONDecodeError:
#         print(f"Ошибка: не удалось декодировать JSON из файла {file_path}")
#         return None
#
#
# def insert_data(connection, rooms_data, students_data):
#     try:
#         with connection.cursor() as cursor:
#             print("Вставка данных в таблицу 'rooms'...")
#             rooms_to_insert = [(room['id'], room['name']) for room in rooms_data]
#             insert_rooms_query = "INSERT INTO rooms (id, name) VALUES %s ON CONFLICT (id) DO NOTHING;"
#             execute_values(cursor, insert_rooms_query, rooms_to_insert)
#
#             print("Вставка данных в таблицу 'students'...")
#             students_to_insert = [
#                 (s['id'], s['name'], s['birthday'], s['sex'], s['room']) for s in students_data
#             ]
#             insert_students_query = "INSERT INTO students (id, name, birthday, sex, room_id) VALUES %s ON CONFLICT (id) DO NOTHING;"
#             execute_values(cursor, insert_students_query, students_to_insert)
#
#         connection.commit()
#         print("Данные успешно вставлены.")
#
#     except (Exception, psycopg2.Error) as e:
#         print(f"Ошибка при вставке данных: {e}")
#         connection.rollback()
