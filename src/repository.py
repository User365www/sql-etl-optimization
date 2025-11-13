from typing import Any, List, Tuple
from loguru import logger


class DormitoryRepository:
    def __init__(self, db_manager: Any) -> None:
        logger.info("Инициализация DormitoryRepository")
        self._db_manager = db_manager

    def _execute_query(self, query: str) -> List[Tuple[Any, ...]]:
        logger.info("Выполнение SQL запроса")
        with self._db_manager.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                logger.debug(f"Запрос выполнен, получено {len(result)} записей")
                return result

    def get_rooms_with_student_count(self) -> List[Tuple[Any, ...]]:
        logger.info("Выполнение запроса: комнаты с количеством студентов")
        query = """
            SELECT  r.name, count(*)
            FROM rooms r JOIN students s ON r.id = s.room_id
            GROUP BY r.id
            ORDER BY r.id;
        """
        return self._execute_query(query)

    def get_top5_rooms_smallest_avg_age(self) -> List[Tuple[Any, ...]]:
        logger.info("Выполнение запроса: топ-5 комнат с наименьшим средним возрастом")
        query = """
            SELECT r.name,
                   round(avg(extract(YEAR FROM age(s.birthday))))::integer AS avg_age
            FROM rooms r JOIN students s ON r.id = s.room_id
            GROUP BY r.id
            ORDER BY avg_age
            limit 5;
        """
        return self._execute_query(query)

    def get_top5_rooms_largest_age_diff(self) -> List[Tuple[Any, ...]]:
        logger.info("Выполнение запроса: топ-5 комнат с наибольшей разницей в возрасте")
        query = """
            SELECT r.name,
                   round(EXTRACT(DAYS
                                 FROM (max(s.birthday)-min(s.birthday))))::integer
                                  AS dif_age
            FROM rooms r JOIN students s
            ON r.id = s.room_id
            GROUP BY r.id
            ORDER BY dif_age DESC
            limit 5;
        """
        return self._execute_query(query)

    def get_rooms_with_mixed_sex(self) -> List[Tuple[Any, ...]]:
        logger.info("Выполнение запроса: комнаты со студентами разного пола")
        query = """
            SELECT r.name
            FROM rooms r JOIN students s
            ON r.id = s.room_id
            GROUP BY r.id
            HAVING count(DISTINCT s.sex) > 1
            ORDER BY r.id;
        """
        return self._execute_query(query)
