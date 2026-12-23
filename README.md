# Task Tracker CLI

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/tests-16%20passed-brightgreen)

Консольная программа для фильтрации, анализа и получения
статистики по задачам. Разработана в рамках лабораторной
работ № 10 и 11 по Python.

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
│       ├── logger.py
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
├── debugging/
├── benchmark.py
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

Запускать команды из корня проекта. Путь к src задаётся автоматически.

## 5. Примеры запуска

### Демонстрация в PowerShell

Выполняйте команды по порядку из корня проекта в одном окне PowerShell.

**1. Показать справку**

```powershell
python main.py --help
```

**2. Показать входной файл**

```powershell
Get-Content data/input.json -Encoding UTF8
```

**3. Оставить задачи с приоритетом от 3 включительно и показать подробный вывод**

```powershell
python main.py -i data/input.json -m process --min-priority 3 -v
```

**4. Показать выходной файл**

```powershell
Get-Content data/output.json -Encoding UTF8
```

В примере из пяти задач остаются три с приоритетами 5, 4 и 5.

**5. Запустить все тесты**

```powershell
python -m unittest discover -s tests -t . -v
```

### Дополнительные примеры

При повторном запуске режима `process` с тем же путём программа перезапишет выходной файл.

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

Запуск прежних тестов ЛР10 в PowerShell:

```bash
python -m unittest discover -s tests -t . -v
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

## ЛР11. Логирование

~~~powershell
python main.py -i data/input.json --min-priority 5
python main.py -i data/input.json --min-priority 5 -v
Get-Content data/app.log -Encoding UTF8 -Tail 10
~~~

INFO показывает ход работы, WARNING - предупреждения, ERROR - ошибки. С -v видны и сообщения DEBUG. В файл все уровни дописываются при каждом запуске обработки.

## Отладка

Открыть debugging/bug.py в VS Code. Поставить точку слева от строки 193. F5 - Python File, F11 - войти в фильтр, F10 - сделать шаг. На строке 194 проверить result. [Таблица семи ошибок](REPORT_DEBUGGING.md).

~~~powershell
python debugging/fixed_closure_2.py
~~~

## Профилирование

~~~powershell
python benchmark.py
python -m cProfile -s cumulative main.py -i data/input.json --min-priority 5
~~~

Первая команда сравнивает режимы через timeit и показывает пять функций по cProfile. Вторая измеряет запуск всей программы с импортами и файлами. [Результаты](REPORT_PROFILING.md).

## 11. Автор

Кочев Михаил Дмитриевич

Группа ИТ-8

ПГНИУ, ИКНТ

2026 год