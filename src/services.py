from src.models import Task

class TaskService:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, description):
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty.")
        task = Task(self.next_id, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_tasks(self):
        return self.tasks[:] # Return a copy to prevent external modification

    def update_task(self, task_id, new_description):
        if not isinstance(task_id, int) or task_id < 1:
            raise ValueError("Task ID must be a positive integer.")
        if not new_description or not new_description.strip():
            raise ValueError("New description cannot be empty.")

        for task in self.tasks:
            if task.id == task_id:
                task.description = new_description
                return task
        return None # Task not found

    def toggle_task_status(self, task_id):
        if not isinstance(task_id, int) or task_id < 1:
            raise ValueError("Task ID must be a positive integer.")
            
        for task in self.tasks:
            if task.id == task_id:
                task.completed = not task.completed
                return task
        return None # Task not found

    def delete_task(self, task_id):
        if not isinstance(task_id, int) or task_id < 1:
            raise ValueError("Task ID must be a positive integer.")
            
        initial_len = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        return initial_len > len(self.tasks) # True if a task was deleted