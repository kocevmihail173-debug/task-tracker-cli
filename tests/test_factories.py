import pytest
from task_tracker.factories import (
    create_priority_filter, create_status_filter, create_deadline_filter, create_pipeline
)


@pytest.mark.parametrize("limit, count", [(2, 2), (5, 1), (6, 0)])
def test_priority(tasks, limit, count):
    by_priority = create_priority_filter(limit)
    assert len(by_priority(tasks)) == count


def test_status(tasks):
    assert create_status_filter("done")(tasks) == [tasks[1]]


def test_deadline(tasks):
    assert create_deadline_filter(0)(tasks) == [tasks[0]]


def test_empty_input():
    assert create_priority_filter(3)([]) == []


def test_independent_filters(tasks):
    low = create_priority_filter(2)
    high = create_priority_filter(5)
    assert low(tasks) == tasks
    assert high(tasks) == [tasks[0]]


def test_order(tasks):
    def first(items):
        return items[:1]

    pipeline = create_pipeline([create_status_filter("done"), first])
    assert pipeline(tasks) == [tasks[1]]
