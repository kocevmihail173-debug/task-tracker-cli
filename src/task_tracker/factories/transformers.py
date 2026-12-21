"""Задание 1. Фабрики фильтров для списка задач."""

from datetime import date, timedelta
from collections.abc import Callable


def create_priority_filter(min_priority: int) -> Callable[[list[dict]], list[dict]]:
    """Создаёт фильтр задач по минимальному приоритету."""

    def filter_by_priority(tasks: list[dict]) -> list[dict]:
        """Оставляет задачи с приоритетом от min_priority и выше."""
        return [task for task in tasks if task["priority"] >= min_priority]

    return filter_by_priority


def create_status_filter(status: str) -> Callable[[list[dict]], list[dict]]:
    """Создаёт фильтр задач по статусу."""

    def filter_by_status(tasks: list[dict]) -> list[dict]:
        """Оставляет задачи с указанным статусом."""
        return [task for task in tasks if task["status"] == status]

    return filter_by_status


def create_deadline_filter(days_left: int) -> Callable[[list[dict]], list[dict]]:
    """Создаёт фильтр задач по сроку выполнения."""

    def filter_by_deadline(tasks: list[dict]) -> list[dict]:
        """Оставляет задачи со сроком от сегодняшнего дня до указанной границы."""
        today = date.today()
        last_day = today + timedelta(days=days_left)
        return [task for task in tasks if today <= task["deadline"] <= last_day]

    return filter_by_deadline


def create_pipeline(
    filters: list[Callable[[list[dict]], list[dict]]]
) -> Callable[[list[dict]], list[dict]]:
    """Собирает фильтры в одну функцию и применяет их слева направо."""

    filters = tuple(filters)

    def apply_filters(tasks: list[dict]) -> list[dict]:
        """Последовательно применяет фильтры к задачам."""
        result = list(tasks)
        for filter_func in filters:
            result = filter_func(result)
        return result

    return apply_filters