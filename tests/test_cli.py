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
