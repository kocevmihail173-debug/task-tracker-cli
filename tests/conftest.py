from datetime import date, timedelta
import pytest


@pytest.fixture
def tasks():
    today = date.today()
    return [
        {"title": "Отчёт", "priority": 5, "status": "new", "deadline": today},
        {"title": "Почта", "priority": 2, "status": "done", "deadline": today + timedelta(days=2)},
    ]
