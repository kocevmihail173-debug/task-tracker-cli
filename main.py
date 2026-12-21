"""Консольная программа для обработки задач."""

import argparse
import sys
import json
from pathlib import Path
from datetime import date

from task_tracker.analyzers import TaskBoard
from task_tracker.pipeline import TaskPipeline
from task_tracker.factories import (
    create_priority_filter,
    create_status_filter,
    create_deadline_filter,
)
from contextlib import redirect_stdout

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""

    parser = argparse.ArgumentParser(
        description="Программа для обработки задач"
    )

    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="Путь к входному файлу"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default="data/output.json",
        help="Путь к выходному файлу"
    )

    parser.add_argument(
        "-m", "--mode",
        type=str,
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Подробный вывод"
    )

    parser.add_argument(
        "--min-priority",
        type=int,
        default=None,
        help="Минимальный приоритет задачи"
    )

    parser.add_argument(
        "--status",
        type=str,
        default=None,
        help="Статус задачи"
    )

    parser.add_argument(
        "--days-left",
        type=int,
        default=None,
        help="Количество дней до дедлайна"
    )

    return parser.parse_args()

def build_filters(args: argparse.Namespace) -> list:
    """Создаёт список фильтров по аргументам."""

    filters = []

    if args.min_priority is not None:
        filters.append(create_priority_filter(args.min_priority))

    if args.status is not None:
        filters.append(create_status_filter(args.status))

    if args.days_left is not None:
        filters.append(create_deadline_filter(args.days_left))

    if not filters:
        print("Предупреждение: фильтры не заданы")

    return filters

def mode_process(data: list[dict], args: argparse.Namespace) -> list[dict]:
    """Обрабатывает задачи через конвейер фильтров."""

    filters = build_filters(args)

    if not filters:
        return data

    pipeline = TaskPipeline(filters)

    if args.verbose:
        return pipeline.process(data)

    with redirect_stdout(None):
        return pipeline.process(data)

def mode_analyze(data: list[dict], args: argparse.Namespace) -> None:
    """Анализирует задачи и выводит историю фильтрации."""

    board = TaskBoard(data)
    filters = build_filters(args)

    for filter_func in filters:
        board(filter_func)

        if args.verbose:
            print("Применён фильтр:", filter_func.__name__)
            print("Осталось задач:", len(board))

    print(board)
    print("История операций:", board.history())

def mode_stats(data: list[dict], args: argparse.Namespace) -> None:
    """Выводит статистику по задачам."""

    tasks = mode_process(data, args)
    board = TaskBoard(tasks)

    print("Количество задач:", len(board))

    if not tasks:
        return

    priorities = [task["priority"] for task in tasks]
    statuses = {task["status"] for task in tasks}

    print("Минимальный приоритет:", min(priorities))
    print("Максимальный приоритет:", max(priorities))
    print("Средний приоритет:", round(sum(priorities) / len(tasks), 2))
    print("Уникальные статусы:", sorted(statuses))


def main() -> int:
    """Запускает программу и выбирает режим работы."""

    args = parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    data = json.loads(input_path.read_text(encoding="utf-8"))

    for task in data:
        task["deadline"] = date.fromisoformat(task["deadline"])

    if args.verbose:
        print("Загружено задач:", len(data))
        print("Режим работы:", args.mode)

    if args.mode == "process":
        result = mode_process(data, args)

        output_path.parent.mkdir(parents=True, exist_ok=True)

        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=4, default=str),
            encoding="utf-8"
        )

        print("Результат сохранён:", output_path)

    elif args.mode == "analyze":
        mode_analyze(data, args)

    elif args.mode == "stats":
        mode_stats(data, args)

    return 0


if __name__ == "__main__":
    sys.exit(main())