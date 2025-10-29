import psycopg2
import os
from dotenv import load_dotenv
from contextlib import contextmanager
from loguru import logger

load_dotenv('G:\\ETL_task\\.env')
class DatabaseManager:
    def __init__(self):
        logger.info('Инициализация DatabaseManager')
        self._db_config = {
            'host': os.getenv('DB_HOST'),
            'port': os.getenv('DB_PORT'),
            'user': os.getenv('DB_USER'),
            'password': os.getenv('DB_PASSWORD')
        }
        self._connection = None

    def _connect(self):
        if self._connection is None or self._connection.closed:
            try:
                logger.debug('Установка соединения с БД')
                self._connection = psycopg2.connect(**self._db_config)
                logger.info('Соединение успешно установлено')
            except (Exception, psycopg2.Error) as e:
                logger.error(f'Ошибка подключения к бд: {e}')
                raise Exception(e)

    def _disconnect(self):
        if self._connection or not self._connection.closed:
            logger.debug('Закрытие соединения с бд')
            self._connection.close()
            logger.info('Соединение с бд закрыто')

    @contextmanager
    def get_connection(self):
        self._connect()
        try:
            logger.debug('Получение соединения с бд')
            yield self._connection
        finally:
            self._disconnect()












# import psycopg2
# import os
# from contextlib import contextmanager
# from dotenv import load_dotenv
#
# load_dotenv('G:/ETL_task/env')
#
# def get_connection():
#     try:
#         conn = psycopg2.connect(
#             host=os.getenv('DB_HOST'),
#             port=os.getenv('DB_PORT', 5432),
#             dbname=os.getenv('DB_NAME'),
#             user=os.getenv('DB_USER'),
#             password=os.getenv('DB_PASSWORD')
#         )
#         print("Соединение с базой данных установлено успешно.")
#         return conn
#     except psycopg2.OperationalError as e:
#         print(f"Ошибка подключения к базе данных: {e}")
#         return None
#
#
# def create_tables(connection):
#     create_table_queries = [
#         """
#         CREATE TABLE IF NOT EXISTS rooms (
#             id INTEGER PRIMARY KEY,
#             name VARCHAR(255) NOT NULL
#         );
#         """,
#         """
#         CREATE TABLE IF NOT EXISTS students (
#             id INTEGER PRIMARY KEY,
#             name VARCHAR(255) NOT NULL,
#             birthday TIMESTAMP,
#             sex VARCHAR(1),
#             room_id INTEGER,
#             FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE SET NULL
#         );
#         """
#     ]
#
#     try:
#         with connection.cursor() as cursor:
#             for query in create_table_queries:
#                 cursor.execute(query)
#         connection.commit()
#         print("Таблицы 'rooms' и 'students' успешно созданы или уже существуют.")
#     except (psycopg2.Error, psycopg2.DatabaseError) as e:
#         print(f"Ошибка при создании таблиц: {e}")
#         connection.rollback()