import pytest
from src.services import TaskService
from src.models import Task

@pytest.fixture
def task_service():
    return TaskService()

def test_add_task(task_service):
    task = task_service.add_task("Buy groceries")
    assert isinstance(task, Task)
    assert task.id == 1
    assert task.description == "Buy groceries"
    assert not task.completed
    assert len(task_service.get_tasks()) == 1

    task2 = task_service.add_task("Walk the dog")
    assert task2.id == 2
    assert len(task_service.get_tasks()) == 2

def test_add_task_empty_description_raises_error(task_service):
    with pytest.raises(ValueError, match="Task description cannot be empty."):
        task_service.add_task("")
    with pytest.raises(ValueError, match="Task description cannot be empty."):
        task_service.add_task("   ")

def test_get_tasks_empty(task_service):
    assert task_service.get_tasks() == []

def test_get_tasks_not_empty(task_service):
    task_service.add_task("Task 1")
    task_service.add_task("Task 2")
    tasks = task_service.get_tasks()
    assert len(tasks) == 2
    assert tasks[0].description == "Task 1"
    assert tasks[1].description == "Task 2"

def test_update_task_success(task_service):
    task = task_service.add_task("Original description")
    updated_task = task_service.update_task(task.id, "New description")
    assert updated_task is not None
    assert updated_task.description == "New description"
    assert task_service.get_tasks()[0].description == "New description"

def test_update_task_not_found(task_service):
    task_service.add_task("Task 1")
    updated_task = task_service.update_task(999, "Non-existent task")
    assert updated_task is None

def test_update_task_invalid_id_raises_error(task_service):
    task_service.add_task("Task 1")
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        task_service.update_task(0, "New description")
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        task_service.update_task("abc", "New description")

def test_update_task_empty_description_raises_error(task_service):
    task = task_service.add_task("Original description")
    with pytest.raises(ValueError, match="New description cannot be empty."):
        task_service.update_task(task.id, "")
    with pytest.raises(ValueError, match="New description cannot be empty."):
        task_service.update_task(task.id, "   ")

def test_toggle_task_status_success(task_service):
    task = task_service.add_task("Task to complete")
    assert not task.completed
    
    toggled_task = task_service.toggle_task_status(task.id)
    assert toggled_task is not None
    assert toggled_task.completed

    toggled_task_again = task_service.toggle_task_status(task.id)
    assert toggled_task_again is not None
    assert not toggled_task_again.completed

def test_toggle_task_status_not_found(task_service):
    task_service.add_task("Task 1")
    toggled_task = task_service.toggle_task_status(999)
    assert toggled_task is None

def test_toggle_task_status_invalid_id_raises_error(task_service):
    task_service.add_task("Task 1")
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        task_service.toggle_task_status(0)
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        task_service.toggle_task_status("abc")

def test_delete_task_success(task_service):
    task1 = task_service.add_task("Task 1")
    task2 = task_service.add_task("Task 2")
    
    deleted = task_service.delete_task(task1.id)
    assert deleted is True
    assert len(task_service.get_tasks()) == 1
    assert task_service.get_tasks()[0].id == task2.id

def test_delete_task_not_found(task_service):
    task_service.add_task("Task 1")
    deleted = task_service.delete_task(999)
    assert deleted is False
    assert len(task_service.get_tasks()) == 1

def test_delete_task_invalid_id_raises_error(task_service):
    task_service.add_task("Task 1")
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        task_service.delete_task(0)
    with pytest.raises(ValueError, match="Task ID must be a positive integer."):
        task_service.delete_task("abc")