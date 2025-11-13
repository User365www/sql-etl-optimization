import argparse
import os
from typing import Any, List, Tuple

from loguru import logger

from .database import DatabaseManager
from .formatters import get_formatter
from .loader import DataLoader
from .repository import DormitoryRepository

logger.add("etl.log", rotation="10 MB", level="INFO", encoding="utf-8")


def save_results(data: str, filename: str) -> None:
    logger.debug(f"Сохранение результата в файл: {filename}")
    filepath = f"results/{filename}"
    directory = os.path.dirname(filepath)
    os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(data)
    logger.info(f"Результаты успешно сохранены в файл: {filename}")


def main() -> None:
    logger.info("Запуск ETL проекта")

    db_manager = DatabaseManager()
    repository = DormitoryRepository(db_manager)
    data_loader = DataLoader(db_manager)

    parser = argparse.ArgumentParser(
        description="ETL процесс для анализа данных общежития"
    )
    parser.add_argument("query_index", type=int, help="Индекс запроса 1-4")
    parser.add_argument(
        "format", type=str, choices=["json", "xml"], help="Выбор формата json или xml"
    )
    parser.add_argument("--students", type=str, help="Путь файла данных о студентах")
    parser.add_argument("--rooms", type=str, help="Путь файла данных о комнатах")

    args = parser.parse_args()

    logger.debug(f"Аргументы командной: {args}")

    if args.students and args.rooms:
        logger.info("Загрузка данных в базу")
        data_loader.insert_data(args.rooms, args.students)

    query_index = args.query_index
    output_format = args.format
    logger.info(f"Выполнение запроса №{query_index} в формате {output_format}")
    formatter = get_formatter(output_format)

    if query_index == 1:
        headers: List[str] = ["room_name", "students_count"]
        data: List[Tuple[Any, ...]] = repository.get_rooms_with_student_count()
        filename = f"1_student_count_by_room.{output_format}"
    elif query_index == 2:
        headers: List[str] = ["room_name", "average_age"]
        data: List[Tuple[Any, ...]] = repository.get_top5_rooms_smallest_avg_age()
        filename = f"2_top5_rooms_smallest_avg_age.{output_format}"
    elif query_index == 3:
        headers: List[str] = ["room_name", "age_difference_days"]
        data: List[Tuple[Any, ...]] = repository.get_top5_rooms_largest_age_diff()
        filename = f"3_top5_rooms_largest_age_diff.{output_format}"
    elif query_index == 4:
        headers: List[str] = ["room_name"]
        data: List[Tuple[Any, ...]] = repository.get_rooms_with_mixed_sex()
        filename = f"4_rooms_with_mixed_sex.{output_format}"
    else:
        logger.error(f"Неверный индекс запроса: {query_index}")
        return

    logger.debug("Форматирование результатов")
    formatted_data = formatter.format(data, headers)
    save_results(formatted_data, filename)
    logger.info(f"ETL процесс успешно завершен. Результат сохранен в {filename}")


if __name__ == "__main__":
    main()
