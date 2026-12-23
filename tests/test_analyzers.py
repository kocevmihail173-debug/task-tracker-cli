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

    def test_statistics(self):
        board = TaskBoard([
            {"priority": 2, "status": "new"},
            {"priority": 5, "status": "done"},
            {"priority": 3, "status": "new"},
        ])
        self.assertEqual(board.statistics(), {
            "Количество задач": 3,
            "Минимальный приоритет": 2,
            "Максимальный приоритет": 5,
            "Средний приоритет": 3.33,
            "Уникальные статусы": ["done", "new"],
        })

    def test_empty_statistics(self):
        self.assertEqual(TaskBoard([]).statistics(), {"Количество задач": 0})


def test_board_text(tasks):
    board = TaskBoard(tasks)
    assert "Задач на доске: 2" in str(board)
    assert "Отчёт" in str(board)


def test_history_copy(tasks):
    board = TaskBoard(tasks)
    board(create_priority_filter(5))
    board.history().clear()
    assert board.history() == ["filter_by_priority"]
