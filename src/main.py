import argparse
from loguru import logger
from database import DatabaseManager
from loader import DataLoader
from repository import DormitoryRepository
from formatters import get_formatter

logger.add("etl.log", rotation="10 MB", level="INFO", encoding="utf-8")

def save_results(data, filename):
    logger.debug(f'Сохранение результата в файл: {filename}')
    with open(f'results/{filename}', 'w', encoding='utf-8') as f:
        f.write(data)
    logger.info(f'Результаты успешно сохранены в файл: {filename}')

def main():
    logger.info('Запуск ETL проекта')

    db_manager = DatabaseManager()
    repository = DormitoryRepository(db_manager)
    data_loader = DataLoader(db_manager)

    parser = argparse.ArgumentParser(description='ETL процесс для анализа данных общежития')
    parser.add_argument('query_index', type=int, help='Индекс запроса 1-4')
    parser.add_argument('format', type=str, choices=['json', 'xml'], help='Выбор формата json или xml')
    parser.add_argument('--students', type=str, help='Путь файла данных о студентах')
    parser.add_argument('--rooms', type=str, help='Путь файла данных о комнатах')

    args = parser.parse_args()

    logger.debug(f'Аргументы командной: {args}')

    if args.students and args.rooms:
        logger.info("Загрузка данных в базу")
        data_loader.insert_data(args.rooms, args.students)

    query_index = args.query_index
    output_format = args.format
    logger.info(f"Выполнение запроса №{query_index} в формате {output_format}")
    formatter = get_formatter(output_format)

    if query_index == 1:
        headers = ['room_name', 'students_count']
        data = repository.get_rooms_with_student_count()
        filename = f'1_student_count_by_room.{output_format}'
    elif query_index == 2:
        headers = ["room_name", "average_age"]
        data = repository.get_top5_rooms_smallest_avg_age()
        filename = f'2_top5_rooms_smallest_avg_age.{output_format}'
    elif query_index == 3:
        headers = ["room_name", "age_difference_days"]
        data = repository.get_top5_rooms_largest_age_diff()
        filename = f'3_top5_rooms_largest_age_diff.{output_format}'
    elif query_index == 4:
        headers = ["room_name"]
        data = repository.get_rooms_with_mixed_sex()
        filename = f'4_rooms_with_mixed_sex.{output_format}'
    else:
        logger.error(f"Неверный индекс запроса: {query_index}")
        return

    logger.debug("Форматирование результатов")
    formatted_data = formatter.format(data,headers)
    save_results(formatted_data, filename)
    logger.info(f"ETL процесс успешно завершен. Результат сохранен в {filename}")

if __name__ == '__main__':
    main()






# import json
# import database
# import loader
# import repository
#
#
# def main():
#     conn = db_connector.get_connection()
#     if not conn:
#         print("Не удалось подключиться к БД. Завершение работы.")
#         return
#
#     try:
#         db_connector.create_tables(conn)
#         rooms = data_loader.load_json_data('data/rooms.json')
#         students = data_loader.load_json_data('data/students.json')
#         data_loader.insert_data(conn, rooms, students)
#
#         #Запрос 1: Список комнат и количество студентов
#         print("Выполняется запрос 1...")
#         query1_data = queries.get_rooms_with_student_count(conn)
#         if query1_data:
#             query1_headers = ["room_name", "students_count"]
#             query1_result_list = [dict(zip(query1_headers, row)) for row in query1_data]
#             with open('results/1_rooms_student_count.json', 'w', encoding='utf-8') as f:
#                 json.dump(query1_result_list, f, indent=4, ensure_ascii=False)
#             print("Результат запроса 1 сохранен.")
#
#         #Запрос 2: 5 комнат с наименьшим средним возрастом
#         print("Выполняется запрос 2...")
#         query2_data = queries.get_top5_rooms_smallest_avg_age(conn)
#         if query2_data:
#             query2_headers = ["room_name", "average_age"]
#             query2_result_list = [dict(zip(query2_headers, row)) for row in query2_data]
#             with open('results/2_rooms_smallest_avg_age.json', 'w', encoding='utf-8') as f:
#                 json.dump(query2_result_list, f, indent=4, ensure_ascii=False)
#             print("Результат запроса 2 сохранен.")
#
#         #Запрос 3: 5 комнат с наибольшей разницей в возрасте
#         print("Выполняется запрос 3...")
#         query3_data = queries.get_top5_rooms_largest_age_diff(conn)
#         if query3_data:
#             query3_headers = ["room_name", "age_difference_days"]
#             query3_result_list = [
#                 dict(zip(query3_headers, (row[0], row[1].days))) for row in query3_data
#             ]
#             with open('results/3_rooms_largest_age_diff.json', 'w', encoding='utf-8') as f:
#                 json.dump(query3_result_list, f, indent=4, ensure_ascii=False)
#             print("Результат запроса 3 сохранен.")
#
#         #Запрос 4: Комнаты со студентами разного пола
#         print("Выполняется запрос 4...")
#         query4_data = queries.get_rooms_with_mixed_sex(conn)
#         if query4_data:
#             query4_headers = ["room_name"]
#             query4_result_list = [dict(zip(query4_headers, row)) for row in query4_data]
#             with open('results/4_rooms_with_mixed_sex.json', 'w', encoding='utf-8') as f:
#                 json.dump(query4_result_list, f, indent=4, ensure_ascii=False)
#             print("Результат запроса 4 сохранен.")
#
#     finally:
#         if conn:
#             conn.close()
#             print("\nСоединение с базой данных закрыто. Работа завершена.")
#
# if __name__ == '__main__':
#     main()