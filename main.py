"""Консольная программа для обработки задач."""
import logging
from task_tracker import __version__
from task_tracker.display import status_name, task_table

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

def setup_logging() -> None:
    """Настраивает журнал работы программы."""

    Path("data").mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=Path("data") / "app.log",
        filemode="a",
        encoding="utf-8",
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""

    parser = argparse.ArgumentParser(
        description="Программа для обработки задач",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Примеры запуска\n"
            "  python main.py -i data/input.json -m process --min-priority 3 -v\n"
            "  python main.py -i data/input.json -m analyze --status done\n"
            "  python main.py -i data/input.json -m stats --days-left 7"
        )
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

    args = parser.parse_args()
    max_days = (date.max - date.today()).days
    if args.days_left is not None and not 0 <= args.days_left <= max_days:
        parser.error(f"--days-left должен быть в диапазоне от 0 до {max_days}")
    return args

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
        logging.warning("Фильтры не заданы")

    return filters

def filter_label(name: str, args: argparse.Namespace) -> str:
    """Показывает условие фильтра вместе с выбранным значением."""
    if name == "filter_by_priority":
        return f"Приоритет от {args.min_priority}"
    if name == "filter_by_status":
        return f"Статус: {status_name(args.status)}"
    if name == "filter_by_deadline":
        return f"Дней до срока: от 0 до {args.days_left}"
    return name


def mode_process(data: list[dict], args: argparse.Namespace) -> list[dict]:
    """Обрабатывает задачи через конвейер фильтров."""

    filters = build_filters(args)

    if not filters:
        return data

    pipeline = TaskPipeline(filters)

    if args.verbose:
        return pipeline.process(data, label=lambda name: filter_label(name, args))

    with redirect_stdout(None):
        return pipeline.process(data)

def mode_analyze(data: list[dict], args: argparse.Namespace) -> None:
    """Анализирует задачи и выводит историю фильтрации."""

    board = TaskBoard(data)
    filters = build_filters(args)

    for filter_func in filters:
        board(filter_func)
        logging.info("Применён фильтр %s, осталось задач: %d",
                     filter_func.__name__, len(board))

        if args.verbose:
            print(f"  {filter_label(filter_func.__name__, args)} | осталось задач: {len(board)}")

    print()
    print(board)
    history = [filter_label(name, args) for name in board.history()]
    print("\nИстория фильтров:", " -> ".join(history) or "нет")

def mode_stats(data: list[dict], args: argparse.Namespace) -> None:
    """Выводит статистику по задачам."""

    tasks = mode_process(data, args)
    board = TaskBoard(tasks)

    print("\nСтатистика задач")
    for label, value in board.statistics().items():
        if isinstance(value, list):
            value = ", ".join(status_name(item) for item in value)
        print(f"  {label:<25} {value}")

def load_data(path: Path) -> list[dict]:
    """Загружает задачи из JSON-файла."""

    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")

    if not path.is_file():
        raise IsADirectoryError(f"Путь указывает на папку: {path}")

    text = path.read_text(encoding="utf-8")

    if not text.strip():
        print("Предупреждение: файл пустой")
        logging.warning("Файл пустой: %s", path)
        return []

    data = json.loads(text)

    if not isinstance(data, list):
        raise ValueError("Ожидался список задач")

    for task in data:
        if not isinstance(task, dict):
            raise ValueError("Задача должна быть словарём")

        required = {"title", "priority", "status", "deadline"}

        if not required.issubset(task):
            raise ValueError("Отсутствуют обязательные поля задачи")

        if type(task["priority"]) is not int:
            raise ValueError("Приоритет должен быть целым числом")

        if not all(isinstance(task[key], str) for key in ("title", "status", "deadline")):
            raise ValueError("Название, статус и срок должны быть строками")

        task["deadline"] = date.fromisoformat(task["deadline"])

    return data


def save_data(path: Path, data: list[dict]) -> None:
    """Сохраняет задачи в JSON-файл."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=4, default=str)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    """Запускает программу и возвращает код выхода."""

    try:
        setup_logging()
    except OSError as error:
        print("Не удалось открыть журнал:", error, file=sys.stderr)
        return 2

    logging.info("Запуск программы, версия %s", __version__)
    try:
        args = parse_args()
    except SystemExit as error:
        if error.code:
            logging.error("Ошибка аргументов: %s", sys.argv[1:])
        logging.info("Завершение программы, код %s", error.code)
        raise

    logging.info("Аргументы: %s", vars(args))
    code = run(args)
    logging.info("Завершение программы, код %d", code)
    return code


def run(args: argparse.Namespace) -> int:
    """Выполняет выбранный режим работы."""

    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        data = load_data(input_path)
        logging.info("Загружен файл %s, задач: %d", input_path, len(data))
    except PermissionError:
        logging.error("Нет прав на чтение файла: %s", input_path)
        print("Нет прав на чтение файла:", input_path, file=sys.stderr)
        return 1
    except OSError as error:
        logging.error("Ошибка чтения файла %s: %s", input_path, error)
        print("Ошибка чтения файла:", error, file=sys.stderr)
        return 1
    except json.JSONDecodeError as error:
        logging.error("Некорректный JSON в %s: %s", input_path, error)
        print(f"Некорректный JSON в {input_path}, строка {error.lineno}", file=sys.stderr)
        return 3
    except ValueError as error:
        logging.error("Ошибка формата данных в %s: %s", input_path, error)
        print("Ошибка формата данных:", error, file=sys.stderr)
        return 3

    if args.verbose:
        modes = {"process": "Фильтрация", "analyze": "Анализ", "stats": "Сводка"}
        print(f"\n{modes[args.mode]} | загружено задач: {len(data)}")

    if args.mode == "process":
        result = mode_process(data, args)

        try:
            save_data(output_path, result)
            logging.info("Результат сохранён: %s, задач: %d", output_path, len(result))
        except PermissionError:
            logging.error("Нет прав на запись: %s", output_path)
            print("Нет прав на запись:", output_path, file=sys.stderr)
            return 2
        except OSError as error:
            logging.error("Ошибка записи файла %s: %s", output_path, error)
            print("Ошибка записи файла:", error, file=sys.stderr)
            return 2

        if args.verbose:
            print()
            print(task_table(result))
            print()
        print(f"Сохранено задач: {len(result)} | Файл: {output_path}")

    elif args.mode == "analyze":
        mode_analyze(data, args)

    elif args.mode == "stats":
        mode_stats(data, args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
