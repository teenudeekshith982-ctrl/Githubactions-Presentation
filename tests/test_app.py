
import pytest

import app


def setup_function():
    app.tasks.clear()


def test_add_task():
    app.add_task("Learn Python")

    assert len(app.list_tasks()) == 1
    assert app.list_tasks()[0]["task"] == "Learn Python"


def test_add_empty_task():
    with pytest.raises(ValueError):
        app.add_task("")


def test_complete_task():
    app.add_task("Learn AWS")
    app.complete_task(1)

    assert app.list_tasks()[0]["completed"] is True


def test_delete_task():
    app.add_task("Learn Docker")
    app.delete_task(1)

    assert len(app.list_tasks()) == 0


def test_invalid_task():
    with pytest.raises(ValueError):
        app.complete_task(100)


def test_task_stats():
    app.add_task("Learn Python")
    app.add_task("Learn AWS")
    app.complete_task(1)

    stats = app.task_stats()

    assert stats["total"] == 2
    assert stats["completed"] == 1
    assert stats["pending"] == 1
