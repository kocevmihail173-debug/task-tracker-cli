import unittest
from task_tracker.pipeline import TaskPipeline
from task_tracker.factories import create_priority_filter, create_status_filter


class TestPipeline(unittest.TestCase):

    def test_length(self):
        filters = [
            create_priority_filter(3),
            create_status_filter("done")
        ]

        pipeline = TaskPipeline(filters)

        self.assertEqual(len(pipeline), 2)

    def test_process(self):
        tasks = [
            {"priority": 1, "status": "done"},
            {"priority": 3, "status": "new"},
            {"priority": 5, "status": "done"}
        ]

        pipeline = TaskPipeline([
            create_priority_filter(3),
            create_status_filter("done")
        ])

        self.assertEqual(pipeline.process(tasks), [
            {"priority": 5, "status": "done"}
        ])

    def test_empty_pipeline(self):
        tasks = [{"priority": 1}]

        pipeline = TaskPipeline([])

        self.assertEqual(pipeline.process(tasks), tasks)

def test_iteration():
    filters = [create_priority_filter(3), create_status_filter("done")]
    assert list(TaskPipeline(filters)) == filters


def test_order(tasks):
    def first(items):
        return items[:1]

    pipeline = TaskPipeline([create_status_filter("done"), first])
    assert pipeline.process(tasks) == [tasks[1]]
