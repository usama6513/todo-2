
import pytest
from src.models import Task

def test_task_creation():
    task = Task(1, "Buy groceries")
    assert task.id == 1
    assert task.description == "Buy groceries"
    assert task.completed == False

def test_task_creation_completed():
    task = Task(2, "Read a book", True)
    assert task.id == 2
    assert task.description == "Read a book"
    assert task.completed == True

def test_task_description_cannot_be_empty():
    with pytest.raises(ValueError, match="Task description cannot be empty."):
        Task(1, "")
    with pytest.raises(ValueError, match="Task description cannot be empty."):
        Task(1, "   ")

def test_task_id_must_be_positive_integer():
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        Task(0, "Invalid ID task")
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        Task(-1, "Invalid ID task")
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        Task("a", "Invalid ID task")

def test_task_repr():
    task1 = Task(1, "Test task 1")
    assert repr(task1) == "[ ] 1: Test task 1"
    task2 = Task(2, "Test task 2", True)
    assert repr(task2) == "[✓] 2: Test task 2"

def test_task_to_from_dict():
    task_data = {"id": 1, "description": "Sample task", "completed": False}
    task = Task.from_dict(task_data)
    assert task.to_dict() == task_data
