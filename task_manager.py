import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task():
    tasks = load_tasks()
    title = input("Enter task title: ")
    description = input("Enter description: ")

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "DONE" if task.get("completed", False) else "PENDING"
        print(f"{task['id']}. {task['title']} - {status}")
        print(f"   {task['description']}\n")



def update_task():
    tasks = load_tasks()
    task_id = int(input("Enter task ID to update: "))
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = input("New title: ") or task["title"]
            task["description"] = input("New description: ") or task["description"]
            save_tasks(tasks)
            print("Task updated.")
            return
    print("Task not found.")


def delete_task():
    tasks = load_tasks()
    task_id = int(input("Enter task ID to delete: "))
    tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks(tasks)
    print("Task deleted.")


def mark_completed():
    tasks = load_tasks()
    task_id = int(input("Enter task ID to mark as completed: "))
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
            return
    print("Task not found.")


def menu():
    while True:
        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Completed")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            mark_completed()
        elif choice == "6":
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()
