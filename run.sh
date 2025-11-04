#!/bin/bash

if [ "$#" -ne 2 ]; then
    echo "Ошибка: Неверное количество аргументов."
    echo "Использование: ./run.sh <индекс_запроса> <формат>"
    echo "Пример: ./run.sh 1 json"
    exit 1
fi

QUERY_INDEX=$1
FORMAT=$2

echo "Запуск ETL процесса для запроса №${QUERY_INDEX} в формате ${FORMAT}..."

docker-compose up -d db && docker-compose run --rm app python src/main.py ${QUERY_INDEX} ${FORMAT} --rooms data/rooms.json --students data/students.json

echo "ETL процесс завершен. Остановка контейнера с базой данных..."
docker-compose down