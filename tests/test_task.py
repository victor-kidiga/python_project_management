from models.task import Task


def test_mark_complete():

    task = Task("Test")

    task.mark_complete()

    assert task.completed is True