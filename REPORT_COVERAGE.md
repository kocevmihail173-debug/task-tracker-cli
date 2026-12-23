# ЛР12. Покрытие кода

41 тест пройден. Измерены main.py и все модули src/task_tracker. Учебный скрипт отладки, замеры и сами тесты в расчёт не входят.

~~~text
Name                                         Stmts   Miss  Cover   Missing
--------------------------------------------------------------------------
main.py                                        147     19    87%   105, 118-120, 169, 192, 195, 215-217, 236-237, 254-259, 274
src\task_tracker\__init__.py                     4      0   100%
src\task_tracker\analyzers\__init__.py           2      0   100%
src\task_tracker\analyzers\analyzer.py          28      1    96%   28
src\task_tracker\decorators\__init__.py          2      0   100%
src\task_tracker\decorators\tools.py            33      0   100%
src\task_tracker\display.py                     27      3    89%   16, 34-35
src\task_tracker\factories\__init__.py           2      0   100%
src\task_tracker\factories\transformers.py      24      0   100%
src\task_tracker\logger.py                       8      0   100%
src\task_tracker\pipeline\__init__.py            2      0   100%
src\task_tracker\pipeline\processor.py          15      0   100%
--------------------------------------------------------------------------
TOTAL                                          294     23    92%
~~~

Выполнена 271 из 294 строк (92%). В main.py самое низкое покрытие (87%). Среди пропусков - ошибки доступа к файлам, ошибки записи и часть проверок полей. В display.py (89%) пропущены вывод пустого списка и компактный режим узкого терминала. В analyzer.py не проверен заголовок для доски длиннее трёх задач.

Покрытие показывает, какие строки выполнялись во время тестов. Правильность результата проверяют утверждения assert.
