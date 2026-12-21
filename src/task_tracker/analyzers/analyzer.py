"""Задание 3. Доска задач с историей фильтрации."""

from collections.abc import Callable


class TaskBoard:
    """Класс для хранения задач и истории их фильтрации."""

    def __init__(self, tasks: list[dict]) -> None:
        """Создаёт копию списка задач и пустую историю фильтрации."""
        self._tasks = list(tasks)
        self._history: list[str] = []

    def __call__(self, filter_func: Callable[[list[dict]], list[dict]]) -> None:
        """Применяет фильтр к задачам и сохраняет его имя в истории."""
        self._tasks = filter_func(self._tasks)
        self._history.append(filter_func.__name__)

    def __len__(self) -> int:
        """Возвращает количество задач на доске."""
        return len(self._tasks)

    def __str__(self) -> str:
        """Возвращает количество задач и описание первых трёх задач."""
        rows = [f"Доска задач (всего: {len(self)})"]
        for task in self._tasks[:3]:
            rows.append(
                f"- {task['title']} | приоритет {task['priority']} | "
                f"статус {task['status']} | срок {task['deadline']:%d.%m.%Y}"
            )
        return "\n".join(rows)

    def history(self) -> list[str]:
        """Возвращает копию списка названий применённых фильтров."""
        return self._history.copy()

    def statistics(self) -> dict:
        """Возвращает сводку по задачам после фильтрации."""
        result = {"Количество задач": len(self)}
        if not self._tasks:
            return result

        priorities = [task["priority"] for task in self._tasks]
        result["Минимальный приоритет"] = min(priorities)
        result["Максимальный приоритет"] = max(priorities)
        result["Средний приоритет"] = round(sum(priorities) / len(self), 2)
        result["Уникальные статусы"] = sorted({task["status"] for task in self._tasks})
        return result
