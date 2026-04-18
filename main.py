import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Error: Could not read tasks file. Starting with an empty task list.")
        return []
    except Exception as e:
        print(f"Unexpected error while loading tasks: {e}")
        return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        print(f"Error saving tasks: {e}")


def add_task(tasks):
    """Add a new task."""
    title = input("Enter task: ").strip()
    if not title:
        print("Error: Task cannot be empty.")
        return

    task = {
        "title": title,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")


def list_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("No tasks found.")
        return

    print("\nTo-Do List:")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Not Done"
        print(f"{index}. {task['title']} [{status}]")
    print()


def delete_task(tasks):
    """Delete a task by its number."""
    if not tasks:
        print("No tasks to delete.")
        return

    list_tasks(tasks)

    try:
        task_number = int(input("Enter task number to delete: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks(tasks)
            print(f"Deleted task: {removed_task['title']}")
        else:
            print("Error: Task number does not exist.")
    except ValueError:
        print("Error: Please enter a valid number.")


def mark_task_done(tasks):
    """Mark a task as completed."""
    if not tasks:
        print("No tasks to mark as done.")
        return

    list_tasks(tasks)

    try:
        task_number = int(input("Enter task number to mark as done: "))
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            save_tasks(tasks)
            print(f"Task marked as done: {tasks[task_number - 1]['title']}")
        else:
            print("Error: Task number does not exist.")
    except ValueError:
        print("Error: Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("=== To-Do List Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_task_done(tasks)
        elif choice == "5":
            print("Exiting To-Do List Application. Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please select a number between 1 and 5.")

        print()


if __name__ == "__main__":
    main()
