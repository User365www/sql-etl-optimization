import os
from contextlib import contextmanager

import psycopg2
from dotenv import load_dotenv
from loguru import logger

load_dotenv("G:\\ETL_task\\.env")


class DatabaseManager:
    def __init__(self):
        logger.info("Инициализация DatabaseManager")
        self._db_config = {
            "host": os.getenv("DB_HOST"),
            "port": os.getenv("DB_PORT"),
            "user": os.getenv("DB_USER"),
            "password": os.getenv("DB_PASSWORD"),
        }
        self._connection = None

    def _connect(self):
        if self._connection is None or self._connection.closed:
            try:
                logger.debug("Установка соединения с БД")
                self._connection = psycopg2.connect(**self._db_config)
                logger.info("Соединение успешно установлено")
            except (Exception, psycopg2.Error) as e:
                logger.error(f"Ошибка подключения к бд: {e}")
                raise Exception(e)

    def _disconnect(self):
        if self._connection is not None and not self._connection.closed:
            logger.debug("Закрытие соединения с бд")
            self._connection.close()
            logger.info("Соединение с бд закрыто")

    @contextmanager
    def get_connection(self):
        self._connect()
        try:
            logger.debug("Получение соединения с бд")
            yield self._connection
        finally:
            self._disconnect()
