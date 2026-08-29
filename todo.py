"""
DecodeLabs Industrial Training Kit
Project 1: To-Do List
Python Programming

A command-line To-Do List application demonstrating:
- Lists
- append()
- Loops
- Dictionaries
- Functions
- Conditional statements
- Input / Process / Output (IPO)
"""

tasks = []
next_id = 1


def add_task():
    """Add a new task to the task list."""
    global next_id

    task_name = input("Enter task: ").strip()

    if not task_name:
        print("Task cannot be empty.")
        return

    task = {
        "id": next_id,
        "task": task_name,
        "completed": False
    }

    tasks.append(task)
    next_id += 1
    print("Task added successfully.")


def view_tasks():
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        print(f'{task["id"]}. {task["task"]} [{status}]')

    print("================================")


def complete_task():
    """Mark a task as completed."""
    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:
        task_id = int(input("\nEnter task ID to complete: "))
    except ValueError:
        print("Please enter a valid numeric task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print("Task is already completed.")
            else:
                task["completed"] = True
                print("Task marked as completed.")
            return

    print("Task ID not found.")


def delete_task():
    """Delete a task."""
    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks()

    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Please enter a valid numeric task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("Task deleted successfully.")
            return

    print("Task ID not found.")


def display_menu():
    """Display the main menu."""
    print("\n================================")
    print("         TO-DO LIST APP")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    print("================================")


def main():
    """Run the application."""
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("\nThank you for using the To-Do List App!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
