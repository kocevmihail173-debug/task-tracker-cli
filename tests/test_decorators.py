import logging
import pytest
from task_tracker.decorators import log_calls, count_calls, retry


def test_log_calls(caplog):
    @log_calls
    def add(a, b):
        return a + b

    caplog.set_level(logging.DEBUG)
    assert add(2, 3) == 5
    assert "Вызов add" in caplog.text
    assert "Результат: 5" in caplog.text


def test_independent_counters():
    @count_calls
    def first():
        return 1

    @count_calls
    def second():
        return 2

    first()
    first()
    second()
    assert first.call_count == 2
    assert second.call_count == 1


def test_retry_success():
    attempts = 0

    @retry(times=3)
    def read():
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise OSError
        return "ok"

    assert read() == "ok"
    assert attempts == 3


def test_retry_failure():
    @count_calls
    def fail():
        raise ValueError("Ошибка")

    with pytest.raises(ValueError, match="Ошибка"):
        retry(times=3)(fail)()
    assert fail.call_count == 3


def test_metadata():
    @log_calls
    def hello():
        """Приветствие."""
        return "Привет"

    assert hello.__name__ == "hello"
    assert hello.__doc__ == "Приветствие."
