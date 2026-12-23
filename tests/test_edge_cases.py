import pytest
from main import load_data
from task_tracker.decorators import retry
from task_tracker.factories import create_priority_filter
from task_tracker.pipeline import TaskPipeline


def test_empty_pipeline_input():
    assert TaskPipeline([create_priority_filter(5)]).process([]) == []


def test_single_task(tasks):
    assert create_priority_filter(5)(tasks[:1]) == tasks[:1]


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_data(tmp_path / "missing.json")


@pytest.mark.parametrize("text", ["{}", "[1]", "[{}]"])
def test_invalid_data(tmp_path, text):
    path = tmp_path / "bad.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError):
        load_data(path)


def test_zero_attempts():
    with pytest.raises(ValueError):
        retry(0)
