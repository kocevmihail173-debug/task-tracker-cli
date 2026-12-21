"""Задание 4. Конвейер фильтрации задач с выводом каждого шага."""

import logging
from collections.abc import Callable, Iterator


class TaskPipeline:
    """Класс для последовательного применения фильтров к задачам."""

    def __init__(
        self, filters: list[Callable[[list[dict]], list[dict]]]
    ) -> None:
        """Сохраняет список фильтров."""
        self._filters = list(filters)

    def process(
        self, tasks: list[dict], label: Callable[[str], str] = str
    ) -> list[dict]:
        """Последовательно применяет фильтры и выводит результат каждого шага."""
        result = list(tasks)
        for filter_func in self._filters:
            result = filter_func(result)
            logging.info("Применён фильтр %s, осталось задач: %d",
                         filter_func.__name__, len(result))
            print(f"  {label(filter_func.__name__)} | осталось задач: {len(result)}")
        return result

    def __len__(self) -> int:
        """Возвращает количество фильтров в конвейере."""
        return len(self._filters)

    def __iter__(self) -> Iterator[Callable[[list[dict]], list[dict]]]:
        """Возвращает итератор для последовательного перебора фильтров."""
        return iter(self._filters)
