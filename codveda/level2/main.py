
import json
import os

FILE_NAME = "tasks.json"


# Load tasks from JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read tasks file.")
            return []

    return []


# Save tasks to JSON file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a new task
def add_task(tasks):
    task_name = input("Enter your task: ").strip()

    if not task_name:
        print("Task cannot be empty!")
        return

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "task": task_name,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


# View all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n====== YOUR TASKS ======")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(
            f'{task["id"]}. {task["task"]} - {status}'
        )


# Delete a task
def delete_task(tasks):
    view_tasks(tasks)

    try:
        task_id = int(input("\nEnter task ID to delete: "))

        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                save_tasks(tasks)
                print("Task deleted successfully!")
                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid task ID.")


# Mark task as completed
def complete_task(tasks):
    view_tasks(tasks)

    try:
        task_id = int(input("\nEnter task ID to complete: "))

        for task in tasks:
            if task["id"] == task_id:
                if task["completed"]:
                    print("Task is already completed!")
                else:
                    task["completed"] = True
                    save_tasks(tasks)
                    print("Task marked as completed!")
                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid task ID.")


# Main application
def main():

    tasks = load_tasks()

    while True:

        print("\n====== TO-DO LIST APPLICATION ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            delete_task(tasks)

        elif choice == "4":
            complete_task(tasks)

        elif choice == "5":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
