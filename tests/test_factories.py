import unittest
from task_tracker.factories import create_priority_filter


class TestFactories(unittest.TestCase):

    def test_priority_filter(self):
        tasks = [
            {"priority": 1},
            {"priority": 3},
            {"priority": 5}
        ]

        f = create_priority_filter(3)

        self.assertEqual(f(tasks), [
            {"priority": 3},
            {"priority": 5}
        ])

    def test_empty_input(self):
        f = create_priority_filter(3)
        self.assertEqual(f([]), [])

    def test_no_matching_tasks(self):
        tasks = [
            {"priority": 1},
            {"priority": 2}
        ]

        f = create_priority_filter(3)
        self.assertEqual(f(tasks), [])