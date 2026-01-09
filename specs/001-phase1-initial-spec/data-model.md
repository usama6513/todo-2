# Data Model: Phase I - Basic Todo Application

**Date**: 2026-01-09
**Input**: [spec.md](spec.md)

## Entities

### Task

Represents a single to-do item.

**Fields**:

| Field | Type | Description | Constraints |
|---|---|---|---|
| `id` | integer | A unique identifier for the task. | Primary key, auto-incrementing, starts at 1. |
| `description` | string | The text of the task. | Required, cannot be empty or just whitespace. |
| `completed` | boolean | The completion status of the task. | Defaults to `false` on creation. |

**State Transitions**:

- A `Task` is created with `completed: false`.
- The `completed` status can be toggled between `true` and `false`.
- The `description` can be updated at any time.
- A `Task` can be deleted.

## In-Memory Storage Structure

The collection of tasks will be stored in a simple Python list of `Task` objects.

```python
# Example of the data structure in memory
tasks = [
  Task(id=1, description="Buy milk", completed=False),
  Task(id=2, description="Walk the dog", completed=True)
]
```
