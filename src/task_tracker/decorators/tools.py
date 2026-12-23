"""Задание 2. Декораторы для функций, которые работают с задачами."""

import functools
import logging
from collections.abc import Callable
from typing import Any


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор для вывода аргументов и результата вызова функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Выводит информацию о вызове исходной функции."""
        logging.debug("Вызов %s: args=%r, kwargs=%r", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logging.debug("Результат: %r", result)
        return result

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор для подсчёта количества вызовов функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Увеличивает счётчик и вызывает исходную функцию."""
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Создаёт декоратор для повторного вызова функции при ошибке."""

    if times < 1:
        raise ValueError("Число попыток должно быть положительным")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        """Принимает функцию и возвращает её обёртку."""

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            """Повторяет вызов функции до успеха или исчерпания попыток."""
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times:
                        raise

        return wrapper

    return decorator