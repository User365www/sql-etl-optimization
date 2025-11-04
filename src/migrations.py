from loguru import logger


class DatabaseMigrator:
    def __init__(self, db_manager):
        logger.info("Инициализация DatabaseMigrator")
        self.db_manager = db_manager

    def create_tables(self):
        logger.info("Создание таблиц и индексов")
        create_tables_query = [
            """
            CREATE TABLE IF NOT EXISTS rooms (
                id INTEGER PRIMARY KEY,
                name VARCHAR(255) NOT NULL
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                birthday TIMESTAMP,
                sex VARCHAR(1),
                room_id INTEGER,
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE SET NULL
            );
            """,
        ]

        create_indexes_sql = [
            "CREATE INDEX IF NOT EXISTS idx_students_room_id ON students(room_id)",
            "CREATE INDEX IF NOT EXISTS idx_students_room_birthday"
            " ON students(room_id, birthday)",
            "CREATE INDEX IF NOT EXISTS idx_students_room_sex ON students(room_id, sex)",
            "CREATE INDEX IF NOT EXISTS idx_rooms_id ON rooms(id)",
        ]

        try:
            with self.db_manager.get_connection() as conn:
                with conn.cursor() as cursor:
                    logger.debug("Выполнение запросов создания таблиц")
                    for query in create_tables_query:
                        cursor.execute(query)
                    logger.debug("Выполнение запросов создания индексов")
                    for ind in create_indexes_sql:
                        cursor.execute(ind)
                    conn.commit()
                    logger.info("Таблицы и индексы успешно созданы")
        except Exception as e:
            logger.error(f"Ошибка при создании таблиц и индексов: {e}")
            raise e
