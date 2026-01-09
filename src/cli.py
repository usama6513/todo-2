from src.services import TaskService

def display_menu():
    print("\nTodo Application")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Task Complete/Incomplete")
    print("5. Delete Task")
    print("6. Exit")

def main():
    task_service = TaskService()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            description = input("Enter task description: ")
            try:
                task = task_service.add_task(description)
                print(f"Task added: {task.id}: {task.description}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == '2':
            tasks = task_service.get_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Your Tasks ---")
                for task in tasks:
                    status = "✓" if task.completed else " "
                    print(f"[{status}] {task.id}: {task.description}")
                print("------------------")
        elif choice == '3':
            try:
                task_id_str = input("Enter the ID of the task to update: ")
                task_id = int(task_id_str)
                new_description = input("Enter the new description: ")
                updated_task = task_service.update_task(task_id, new_description)
                if updated_task:
                    print(f"Task {task_id} updated to: {updated_task.description}")
                else:
                    print(f"Error: Task with ID {task_id} not found.")
            except ValueError as e:
                print(f"Error: Invalid input. {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
        elif choice == '4':
            try:
                task_id_str = input("Enter the ID of the task to toggle status: ")
                task_id = int(task_id_str)
                toggled_task = task_service.toggle_task_status(task_id)
                if toggled_task:
                    status = "completed" if toggled_task.completed else "incomplete"
                    print(f"Task {task_id} marked as {status}.")
                else:
                    print(f"Error: Task with ID {task_id} not found.")
            except ValueError as e:
                print(f"Error: Invalid input. {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
        elif choice == '5':
            try:
                task_id_str = input("Enter the ID of the task to delete: ")
                task_id = int(task_id_str)
                deleted = task_service.delete_task(task_id)
                if deleted:
                    print(f"Task {task_id} deleted successfully.")
                else:
                    print(f"Error: Task with ID {task_id} not found.")
            except ValueError as e:
                print(f"Error: Invalid input. {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
        elif choice == '6':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
