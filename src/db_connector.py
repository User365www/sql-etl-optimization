import psycopg2
import os
from dotenv import load_dotenv

load_dotenv('G:/ETL_task/env')

def get_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT', 5432),
            dbname=os.getenv('DB_NAME'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD')
        )
        print("Соединение с базой данных установлено успешно.")
        return conn
    except psycopg2.OperationalError as e:
        print(f"Ошибка подключения к базе данных: {e}")
        return None


def create_tables(connection):
    create_table_queries = [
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
        """
    ]

    try:
        with connection.cursor() as cursor:
            for query in create_table_queries:
                cursor.execute(query)
        connection.commit()
        print("Таблицы 'rooms' и 'students' успешно созданы или уже существуют.")
    except (psycopg2.Error, psycopg2.DatabaseError) as e:
        print(f"Ошибка при создании таблиц: {e}")
        connection.rollback()