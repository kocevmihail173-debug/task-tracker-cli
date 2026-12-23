"""Проверки аргументов командной строки."""

import unittest
from contextlib import redirect_stderr
from datetime import date
from io import StringIO
from unittest.mock import patch

from main import parse_args


class TestCLI(unittest.TestCase):

    def parse_days(self, days):
        argv = ["main.py", "-i", "input.json", "--days-left", str(days)]
        with patch("sys.argv", argv):
            return parse_args().days_left

    def test_valid_days(self):
        for days in (0, 7, (date.max - date.today()).days):
            with self.subTest(days=days):
                self.assertEqual(self.parse_days(days), days)

    def test_invalid_days(self):
        for days in (-1, (date.max - date.today()).days + 1, 999999999):
            with self.subTest(days=days), redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as error:
                    self.parse_days(days)
                self.assertEqual(error.exception.code, 2)


import json
import logging
import pytest
from main import main, run
from task_tracker.logger import setup_logging


@pytest.mark.parametrize("mode", ["process", "analyze", "stats"])
def test_modes(mode, tmp_path, monkeypatch, caplog):
    output = tmp_path / "out.json"
    monkeypatch.setattr("sys.argv", [
        "main.py", "-i", "data/input.json", "-o", str(output),
        "-m", mode, "--min-priority", "5", "--status", "done", "-v"
    ])
    caplog.set_level(logging.DEBUG)
    assert run(parse_args()) == 0
    if mode == "process":
        result = json.loads(output.read_text(encoding="utf-8"))
        assert [task["title"] for task in result] == ["Сдать лабораторную по ОС"]
    elif mode == "analyze":
        assert "История фильтров" in caplog.text
    else:
        assert "Статистика задач" in caplog.text


@pytest.mark.parametrize("text, code", [("", 0), ("{", 3), ("{}", 3)])
def test_input_errors(tmp_path, monkeypatch, text, code):
    path = tmp_path / "input.json"
    path.write_text(text, encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["main.py", "-i", str(path), "-m", "stats"])
    assert run(parse_args()) == code


def test_log_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["main.py", "-i", "missing.json"])
    # Изолируем журнал программы от обработчиков pytest.
    with patch("logging.basicConfig") as config:
        setup_logging(True)
        console, file = config.call_args.kwargs["handlers"]
        try:
            assert console.level == logging.DEBUG
            assert file.mode == "a"
        finally:
            file.close()
    with patch("main.setup_logging"):
        assert main() == 1
