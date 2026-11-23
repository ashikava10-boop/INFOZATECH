import json
import os

# File used to store tasks
FILE_NAME = "tasks.json"

# Load tasks from the JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)

                if isinstance(tasks, list):
                    return tasks

                print("Invalid task data. Starting with an empty list.")

        except (json.JSONDecodeError, OSError):
            print("Could not read saved tasks. Starting with an empty list.")

    return []

# Save tasks to the JSON file
def save_tasks():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)
    except OSError:
        print("Error: Unable to save tasks.")

# Add a new task
def add_task():
    description = input("Enter your task: ").strip()

    if description:
        tasks.append({
            "description": description,
            "completed": False
        })

        save_tasks()
        print("Task added successfully!")
    else:
        print("Task description cannot be empty.")

# Display all pending tasks
def view_tasks():
    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if not pending_tasks:
        print("\nNo pending tasks!")
        return

    print("\n===== PENDING TASKS =====")

    for index, task in enumerate(pending_tasks, start=1):
        print(f"{index}. {task['description']}")

# Mark a task as complete
def complete_task():
    pending_tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    if not pending_tasks:
        print("\nNo pending tasks to complete!")
        return

    view_tasks()

    try:
        number = int(input("\nEnter task number to complete: "))

        if 1 <= number <= len(pending_tasks):
            selected_task = pending_tasks[number - 1]
            selected_task["completed"] = True

            save_tasks()
            print("Task marked as completed!")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

# Remove a task
def remove_task():
    if not tasks:
        print("\nNo tasks available to remove!")
        return

    print("\n===== ALL TASKS =====")

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['description']} - {status}")

    try:
        number = int(input("\nEnter task number to remove: "))

        if 1 <= number <= len(tasks):
            removed_task = tasks.pop(number - 1)

            save_tasks()
            print(f"Removed task: {removed_task['description']}")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

# Main application
tasks = load_tasks()

print("\n================================")
print("       TO-DO LIST APPLICATION")
print("================================")

while True:
    print("\n1. Add a new task")
    print("2. View pending tasks")
    print("3. Mark a task as complete")
    print("4. Remove a task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        remove_task()

    elif choice == "5":
        print("\nThank you for using To-Do List Application!")
        print("Your tasks have been saved.")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")