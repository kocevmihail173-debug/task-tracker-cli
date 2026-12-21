import unittest
from task_tracker.analyzers import TaskBoard
from task_tracker.factories import create_priority_filter


class TestAnalyzers(unittest.TestCase):

    def test_length(self):
        tasks = [
            {"priority": 1},
            {"priority": 3}
        ]

        board = TaskBoard(tasks)

        self.assertEqual(len(board), 2)

    def test_filter(self):
        tasks = [
            {"priority": 1},
            {"priority": 3},
            {"priority": 5}
        ]

        board = TaskBoard(tasks)
        board(create_priority_filter(3))

        self.assertEqual(len(board), 2)

    def test_history(self):
        board = TaskBoard([])
        board(create_priority_filter(3))

        self.assertEqual(board.history(), ["filter_by_priority"])