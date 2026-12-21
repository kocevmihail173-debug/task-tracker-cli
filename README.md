# Task Tracker CLI

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/tests-16%20passed-brightgreen)

Консольная программа для фильтрации, анализа и получения
статистики по задачам. Разработана в рамках лабораторной
работы № 10 по Python.

[Репозиторий GitHub](https://github.com/kocevmihail173-debug/task-tracker-cli)

## 1. Вариант

- Вариант ЛР № 8 - Closure_2.
- Предметная область - управление задачами (Task Tracker).

## 2. Формат данных

Выбран формат JSON, поскольку каждая задача содержит
несколько полей различных типов.

## 3. Структура проекта

```text
task-tracker-cli/
├── data/
│   └── input.json
├── examples/
│   └── demo_usage.sh
├── src/
│   └── task_tracker/
│       ├── __init__.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_cli.py
│   ├── test_analyzers.py
│   ├── test_decorators.py
│   ├── test_factories.py
│   └── test_pipeline.py
├── .gitignore
├── LICENSE
├── requirements.txt
├── REPORT.md
├── README.md
└── main.py
```

## 4. Установка

Требуется Python версии 3.10 или выше.

Используются только модули стандартной библиотеки Python.

Клонирование репозитория:

```bash
git clone https://github.com/kocevmihail173-debug/task-tracker-cli.git
cd task-tracker-cli
```

Настройка пути к пакету в Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
```

В Linux и Git Bash:

```bash
export PYTHONPATH=src
```

Настройку пути необходимо выполнять при открытии нового терминала.

## 5. Примеры запуска

Получение справки:

```bash
python main.py --help
```

Фильтрация задач по приоритету:

```bash
python main.py -i data/input.json -m process --min-priority 3 -v
```

Фильтрация по статусу:

```bash
python main.py -i data/input.json -m process --status done
```

Фильтрация по сроку выполнения:

```bash
python main.py -i data/input.json -m process --days-left 7
```

Анализ задач:

```bash
python main.py -i data/input.json -m analyze --status new -v
```

Получение статистики:

```bash
python main.py -i data/input.json -m stats
```

## 6. Формат входного файла

Входной файл представляет собой список задач в формате JSON.

```json
[
    {
        "title": "Сделать лабораторную по Python",
        "priority": 5,
        "status": "new",
        "deadline": "2026-12-25"
    },
    {
        "title": "Купить продукты",
        "priority": 2,
        "status": "done",
        "deadline": "2026-12-22"
    }
]
```

| Поле | Тип | Описание |
|---|---|---|
| title | str | Название задачи |
| priority | int | Приоритет задачи |
| status | str | Статус задачи |
| deadline | str | Срок выполнения в формате YYYY-MM-DD |

## 7. Аргументы командной строки

| Аргумент | Короткий | Тип | По умолчанию | Назначение |
|---|---|---|---|---|
| --input | -i | str | Обязательный | Входной файл |
| --output | -o | str | data/output.json | Выходной файл |
| --mode | -m | str | process | Режим работы |
| --verbose | -v | bool | False | Подробный вывод |
| --min-priority | - | int | None | Минимальный приоритет |
| --status | - | str | None | Статус задачи |
| --days-left | - | int | None | Дней от сегодня до срока включительно, 0 означает сегодня |
| --help | -h | - | - | Справка |

## 8. Режимы работы

### process

Последовательно применяет выбранные фильтры и сохраняет
результат в выходной JSON-файл.

### analyze

Применяет фильтры к доске задач и выводит количество
оставшихся задач, первые три задачи и историю операций.

### stats

Выводит следующие показатели:

- Количество задач.
- Минимальный приоритет.
- Максимальный приоритет.
- Средний приоритет.
- Уникальные статусы.

## 9. Тестирование

Для тестирования используется библиотека unittest.

Запуск всех тестов после настройки PYTHONPATH:

```bash
python -m unittest discover tests -v
```

Всего реализовано 16 тестов для четырёх подпакетов и аргументов CLI.

## 10. Логирование и обработка ошибок

Журнал работы программы сохраняется в файле data/app.log.

| Код выхода | Значение |
|---|---|
| 0 | Успешное выполнение |
| 1 | Ошибка чтения файла |
| 2 | Ошибка записи файла или аргументов |
| 3 | Ошибка формата данных |

## 11. Автор

Кочев Михаил Дмитриевич

Группа ИТ-8

ПГНИУ, ИКНТ

2026 год