# Отчёт по лабораторной работе № 10

**Тема:** Разработка консольной утилиты на Python.

**Выполнил:** Кочев Михаил Дмитриевич  
**Группа:** ИТ-8

## 1. Вариант и предметная область

Вариант лабораторной работы № 8 - Closure_2.

Предметная область - управление задачами (Task Tracker).

Разработана консольная программа для фильтрации задач,
анализа данных и получения статистики.

## 2. Обоснование формата данных

Для хранения данных выбран формат JSON, поскольку каждая
задача содержит несколько полей различных типов.

Каждая задача содержит название, приоритет, статус
и срок выполнения.

## 3. Аргументы командной строки

| Аргумент | Тип | Назначение |
|---|---|---|
| --input, -i | str | Путь к входному файлу |
| --output, -o | str | Путь к выходному файлу |
| --mode, -m | str | Режим работы программы |
| --verbose, -v | bool | Подробный вывод |
| --min-priority | int | Минимальный приоритет |
| --status | str | Фильтрация по статусу |
| --days-left | int | Фильтрация по сроку выполнения |
| --help, -h | flag | Вывод справки |

## 4. История коммитов Git

Команда для просмотра всей истории

```bash
git log --graph --oneline --all
```

Граф на момент подготовки этой версии отчёта, до её фиксации в Git.

```text
* 6b5d5d8 chore: сохранил окончания строк LF в примерах для Bash
* 65be5eb refactor: перенёс расчёт статистики в TaskBoard и добавил проверку диапазона дат
*   9df0275 merge: завершил оформление документации
|\
| * 873b1c3 docs: добавил отчёт по лабораторной работе с результатами тестов
| * 1128560 chore: добавил лицензию MIT и файл зависимостей
| * 87d12d0 docs: добавил README и примеры запуска
|/
*   d27ebab merge: объединил изменения для работы с файлами и журналом
|\
| * 8cb4cc2 feat: реализовал работу с файлами, обработку ошибок и журналирование
|/
*   161822f merge: завершил разработку консольного интерфейса
|\
| * 298b46a chore: добавил пример входных данных
| * 2bac973 feat: добавил интерфейс командной строки на argparse
|/
*   06dfe32 merge: завершил рефакторинг ЛР8
|\
| * 1c51d1e refactor: разделил код ЛР8 на модули
| * 3712838 test: добавил базовые тесты для четырёх подпакетов
|/
* 8d693d9 chore: добавил .gitignore для проекта на Python
```

В процессе разработки использовались отдельные ветки:

- feature/refactoring - перенос кода лабораторной работы № 8.
- feature/cli - разработка консольного интерфейса.
- feature/file-io - работа с файлами и обработка ошибок.
- feature/docs - оформление документации.

## 5. Результаты тестирования

Для тестирования использовалась стандартная библиотека unittest.

Команда запуска:

```bash
python -m unittest discover tests -v
```

Результат выполнения:

```text
test_empty_statistics (test_analyzers.TestAnalyzers.test_empty_statistics) ... ok
test_filter (test_analyzers.TestAnalyzers.test_filter) ... ok
test_history (test_analyzers.TestAnalyzers.test_history) ... ok
test_length (test_analyzers.TestAnalyzers.test_length) ... ok
test_statistics (test_analyzers.TestAnalyzers.test_statistics) ... ok
test_invalid_days (test_cli.TestCLI.test_invalid_days) ... ok
test_valid_days (test_cli.TestCLI.test_valid_days) ... ok
test_count_calls (test_decorators.TestDecorators.test_count_calls) ... ok
test_log_calls (test_decorators.TestDecorators.test_log_calls) ... ok
test_retry (test_decorators.TestDecorators.test_retry) ... ok
test_empty_input (test_factories.TestFactories.test_empty_input) ... ok
test_no_matching_tasks (test_factories.TestFactories.test_no_matching_tasks) ... ok
test_priority_filter (test_factories.TestFactories.test_priority_filter) ... ok
test_empty_pipeline (test_pipeline.TestPipeline.test_empty_pipeline) ... ok
test_length (test_pipeline.TestPipeline.test_length) ... ok
test_process (test_pipeline.TestPipeline.test_process) ... ok

----------------------------------------------------------------------
Ran 16 tests in 0.008s

OK
[LOG] Вызов 'add': args=(2, 3), kwargs={}
[LOG] Результат: 5
filter_by_priority (осталось задач: 2): [{'priority': 3, 'status': 'new'}, {'priority': 5, 'status': 'done'}]
filter_by_status (осталось задач: 1): [{'priority': 5, 'status': 'done'}]
```

Все 16 тестов пройдены. Проверены четыре подпакета и границы аргумента --days-left.

## 6. Проверка негативных сценариев

Проверки выполнены в отдельной копии проекта на Windows. В таблице приведены аргументы после команды python main.py -i, основное сообщение и код выхода.

| Аргументы | Сообщение | Код |
|---|---|---|
| `data/input.json -o new/out.json` | Результат сохранён: new\out.json | 0 |
| `missing.json` | Ошибка чтения файла: Файл не найден: missing.json | 1 |
| `data` | Ошибка чтения файла: Путь указывает на папку: data | 1 |
| `empty.json` | Предупреждение: файл пустой | 0 |
| `broken.json` | Некорректный JSON в broken.json, строка 1 | 3 |
| `wrong.json` | Ошибка формата данных: Ожидался список задач | 3 |
| `locked.json` | Нет прав на чтение файла: locked.json | 1 |
| `readonly.json -o readonly.json` | Нет прав на запись: readonly.json | 2 |
| `data/input.json --days-left 999999999` | main.py: error: --days-left должен быть в диапазоне от 0 до 2912088 | 2 |
| `data/input.json --days-left -1` | main.py: error: --days-left должен быть в диапазоне от 0 до 2912088 | 2 |

Файл empty.json был пустым, broken.json содержал открывающую фигурную скобку, wrong.json содержал пустой объект вместо списка. Для locked.json был установлен запрет совместного доступа, а для readonly.json включён атрибут «Только чтение». При проверке записи использовался временный файл. Папка new создана программой автоматически.

## 7. Журнал работы

Фрагмент data/app.log при фильтрации задач с минимальным приоритетом 3.

```text
[2026-12-21 15:53:45] [INFO] Запуск программы, версия 1.0.0
[2026-12-21 15:53:45] [INFO] Аргументы: {'input': 'data/input.json', 'output': 'data/output.json', 'mode': 'process', 'verbose': True, 'min_priority': 3, 'status': None, 'days_left': None}
[2026-12-21 15:53:45] [INFO] Загружен файл data\input.json, задач: 5
[2026-12-21 15:53:45] [INFO] Применён фильтр filter_by_priority, осталось задач: 3
[2026-12-21 15:53:45] [INFO] Результат сохранён: data\output.json, задач: 3
[2026-12-21 15:53:45] [INFO] Завершение программы, код 0
```

## 8. Вывод

Программа читает задачи из JSON, применяет фильтры, показывает историю операций и рассчитывает статистику. При минимальном приоритете 3 из пяти задач остались три. Ошибки чтения, записи, формата данных и диапазона дат обработаны без вывода трассировки.
