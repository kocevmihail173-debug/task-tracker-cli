import unittest
from task_tracker.decorators import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):

    def test_log_calls(self):
        @log_calls
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)

    def test_count_calls(self):
        @count_calls
        def hello():
            return "Hello"

        hello()
        hello()

        self.assertEqual(hello.call_count, 2)

    def test_retry(self):
        @retry(times=3)
        def divide():
            return 1 / 0

        with self.assertRaises(ZeroDivisionError):
            divide()