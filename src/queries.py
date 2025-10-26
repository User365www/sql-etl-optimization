# def return_results(connection, query):
#     try:
#         with connection.cursor() as cursor:
#             cursor.execute(query)
#             results = cursor.fetchall()
#         return results
#     except Exception as e:
#         print(f"Ошибка в запросе 1: {e}")
#         return None

def get_rooms_with_student_count(connection):
    """Возвращает список комнат с количеством студентов в каждой."""
    query = """
        SELECT  r.name, count(*)
        FROM rooms r JOIN students s ON r.id = s.room_id
        GROUP BY r.id
        ORDER BY r.id;
    """
    with connection.cursor() as cursor:
         cursor.execute(query)
         results = cursor.fetchall()
    return results

def get_top5_rooms_smallest_avg_age(connection):
    """Возвращает 5 комнат с наименьшим средним возрастом студентов."""
    query = """
        SELECT r.name, round(avg(extract(YEAR FROM age(s.birthday))))::integer AS avg_age
        FROM rooms r JOIN students s ON r.id = s.room_id
        GROUP BY r.id
        ORDER BY avg_age
        limit 5;
    """
    with connection.cursor() as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
    return results

def get_top5_rooms_largest_age_diff(connection):
    """Возвращает 5 комнат с наибольшей разницей в возрасте студентов."""
    query = """
        SELECT r.name, max(s.birthday)-min(s.birthday) AS dif_age
        FROM rooms r JOIN students s
        ON r.id = s.room_id 
        GROUP BY r.id 
        ORDER BY dif_age DESC
        limit 5;
    """
    with connection.cursor() as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
    return results

def get_rooms_with_mixed_sex(connection):
    """Возвращает список комнат, где живут студенты разного пола."""
    query = """
        SELECT r.name
        FROM rooms r JOIN students s
        ON r.id = s.room_id 
        GROUP BY r.id
        HAVING count(DISTINCT s.sex) > 1
        ORDER BY r.id;
    """
    with connection.cursor() as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
    return results