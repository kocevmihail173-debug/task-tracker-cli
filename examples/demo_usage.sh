#!/bin/bash

cd "$(dirname "$0")/.." || exit 1

export PYTHONPATH=src

# Справка
python main.py --help

# Фильтрация по приоритету
python main.py -i data/input.json -m process --min-priority 3 -v

# Фильтрация по статусу
python main.py -i data/input.json -m process --status done

# Анализ задач
python main.py -i data/input.json -m analyze --status new -v

# Статистика
python main.py -i data/input.json -m stats

# Фильтрация по сроку
python main.py -i data/input.json -m process --days-left 7
