from loguru import logger

class DormitoryRepository:
    def __init__(self, db_manager):
        logger.info('Инициализация DormitoryRepository')
        self._db_manager = db_manager

    def _execute_query(self, query):
        logger.info(f"Выполнение SQL запроса")
        with self._db_manager.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                logger.debug(f"Запрос выполнен, получено {len(result)} записей")
                return result

    def get_rooms_with_student_count(self):
        logger.info("Выполнение запроса: комнаты с количеством студентов")
        query = '''
            SELECT  r.name, count(*)
            FROM rooms r JOIN students s ON r.id = s.room_id
            GROUP BY r.id
            ORDER BY r.id;
        '''
        return self._execute_query(query)

    def get_top5_rooms_smallest_avg_age(self):
        logger.info("Выполнение запроса: топ-5 комнат с наименьшим средним возрастом")
        query = '''
            SELECT r.name, round(avg(extract(YEAR FROM age(s.birthday))))::integer AS avg_age
            FROM rooms r JOIN students s ON r.id = s.room_id
            GROUP BY r.id
            ORDER BY avg_age
            limit 5;
        '''
        return self._execute_query(query)

    def get_top5_rooms_largest_age_diff(self):
        logger.info("Выполнение запроса: топ-5 комнат с наибольшей разницей в возрасте")
        query = '''
            SELECT r.name, round(EXTRACT(DAYS FROM (max(s.birthday)-min(s.birthday))))::integer AS dif_age
            FROM rooms r JOIN students s
            ON r.id = s.room_id 
            GROUP BY r.id 
            ORDER BY dif_age DESC
            limit 5;
        '''
        return self._execute_query(query)

    def get_rooms_with_mixed_sex(self):
        logger.info("Выполнение запроса: комнаты со студентами разного пола")
        query = '''
            SELECT r.name
            FROM rooms r JOIN students s
            ON r.id = s.room_id 
            GROUP BY r.id
            HAVING count(DISTINCT s.sex) > 1
            ORDER BY r.id;
        '''
        return self._execute_query(query)








# def return_results(connection, query):
#     try:
#         with connection.cursor() as cursor:
#             cursor.execute(query)
#             results = cursor.fetchall()
#         return results
#     except Exception as e:
#         print(f"Ошибка в запросе 1: {e}")
#         return None

# def get_rooms_with_student_count(connection):
#     """Возвращает список комнат с количеством студентов в каждой."""
#     query = """
#         SELECT  r.name, count(*)
#         FROM rooms r JOIN students s ON r.id = s.room_id
#         GROUP BY r.id
#         ORDER BY r.id;
#     """
#     with connection.cursor() as cursor:
#          cursor.execute(query)
#          results = cursor.fetchall()
#     return results
#
# def get_top5_rooms_smallest_avg_age(connection):
#     """Возвращает 5 комнат с наименьшим средним возрастом студентов."""
#      query = """
#         SELECT r.name, round(avg(extract(YEAR FROM age(s.birthday))))::integer AS avg_age
#         FROM rooms r JOIN students s ON r.id = s.room_id
#         GROUP BY r.id
#         ORDER BY avg_age
#         limit 5;
#     """
#     with connection.cursor() as cursor:
#         cursor.execute(query)
#         results = cursor.fetchall()
#     return results
#
# def get_top5_rooms_largest_age_diff(connection):
#     """Возвращает 5 комнат с наибольшей разницей в возрасте студентов."""
#     query = """
#         SELECT r.name, max(s.birthday)-min(s.birthday) AS dif_age
#         FROM rooms r JOIN students s
#         ON r.id = s.room_id
#         GROUP BY r.id
#         ORDER BY dif_age DESC
#         limit 5;
#     """
#     with connection.cursor() as cursor:
#         cursor.execute(query)
#         results = cursor.fetchall()
#     return results
#
# def get_rooms_with_mixed_sex(connection):
#     """Возвращает список комнат, где живут студенты разного пола."""
#     query = """
#         SELECT r.name
#         FROM rooms r JOIN students s
#         ON r.id = s.room_id
#         GROUP BY r.id
#         HAVING count(DISTINCT s.sex) > 1
#         ORDER BY r.id;
#     """
#     with connection.cursor() as cursor:
#         cursor.execute(query)
#         results = cursor.fetchall()
#     return results