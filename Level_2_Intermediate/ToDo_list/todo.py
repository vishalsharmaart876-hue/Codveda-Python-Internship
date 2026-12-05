
import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: Tasks file is empty or corrupted.")
            return []
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    task_name = input("Enter your task: ").strip()

    if task_name == "":
        print("Error: Task cannot be empty!")
        return

    new_id = max([task["id"] for task in tasks], default=0) + 1

    task = {
        "id": new_id,
        "task": task_name,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")

def view_tasks(tasks):
    if not tasks:
        print("No tasks available!")
        return

    print("\n------ YOUR TASKS ------")

    for task in tasks:
        status = "Done" if task["completed"] else "Pending"

        print(f'{task["id"]}. {task["task"]} - {status}')

def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_id = int(input("Enter task ID to delete: "))

        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                save_tasks(tasks)
                print("Task deleted successfully!")
                return

        print("Error: Task ID not found!")

    except ValueError:
        print("Error: Please enter a valid number!")

def mark_done(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_id = int(input("Enter task ID to mark as done: "))

        for task in tasks:
            if task["id"] == task_id:
                if task["completed"]:
                    print("Task is already completed!")
                else:
                    task["completed"] = True
                    save_tasks(tasks)
                    print("Task marked as completed!")
                return

        print("Error: Task ID not found!")

    except ValueError:
        print("Error: Please enter a valid number!")

def main():
    tasks = load_tasks()

    while True:
        print("\n====== TO-DO LIST APPLICATION ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            delete_task(tasks)

        elif choice == "4":
            mark_done(tasks)

        elif choice == "5":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice! Please select 1-5.")

if __name__ == "__main__":
    main()
