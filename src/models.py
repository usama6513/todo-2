
class Task:
    def __init__(self, id, description, completed=False):
        if not isinstance(id, int) or id < 1:
            raise ValueError("Task ID must be a positive integer.")
        if not isinstance(description, str) or not description.strip():
            raise ValueError("Task description cannot be empty.")
        if not isinstance(completed, bool):
            raise ValueError("Task completed status must be a boolean.")

        self.id = id
        self.description = description
        self.completed = completed

    def __repr__(self):
        status = "✓" if self.completed else " "
        return f"[{status}] {self.id}: {self.description}"

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["description"], data["completed"])
