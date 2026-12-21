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
test_filter (test_analyzers.TestAnalyzers.test_filter) ... ok
test_history (test_analyzers.TestAnalyzers.test_history) ... ok
test_length (test_analyzers.TestAnalyzers.test_length) ... ok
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
Ran 12 tests in 0.002s

OK
```

Все 12 тестов успешно пройдены.

## 6. Проверка негативных сценариев

