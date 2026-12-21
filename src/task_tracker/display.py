"""Оформление задач для терминала."""

from shutil import get_terminal_size
from textwrap import wrap


def status_name(status: str) -> str:
    """Возвращает понятное название статуса."""
    names = {"new": "Новая", "in_progress": "В работе", "done": "Выполнена"}
    return names.get(status, status)


def task_table(tasks: list[dict]) -> str:
    """Переносит длинные названия внутри столбца."""
    if not tasks:
        return "Подходящих задач нет."

    width = min(get_terminal_size().columns - 1, 96)
    title_width = max(16, min(width - 36, max(len(t.get("title", "")) for t in tasks)))
    row = f"{{:<{title_width}}}  {{:^9}}  {{:<11}}  {{:<10}}"
    header = row.format("Задача", "Приоритет", "Статус", "Срок")
    compact = width < 52 or any(
        len(status_name(t.get("status", "-"))) > 11 or len(str(t.get("priority", "-"))) > 9
        for t in tasks
    )
    lines = [] if compact else [header, "-" * len(header)]
    for task in tasks:
        title = task.get("title", "Без названия")
        status = status_name(task.get("status", "-"))
        priority = task.get("priority", "-")
        deadline = task.get("deadline")
        date_text = deadline.strftime("%d.%m.%Y") if deadline else "-"
        if compact:
            lines.extend([title, f"Приоритет {priority} | {status} | {date_text}", ""])
            continue
        parts = wrap(title, title_width) or ["-"]
        lines.append(row.format(parts[0], priority, status, date_text))
        lines.extend(parts[1:])
    return "\n".join(lines).rstrip()
