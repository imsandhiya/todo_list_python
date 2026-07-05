import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f)

tasks = load_tasks()

def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet!")
    else:
        for i, task in enumerate(tasks):
            print(f"{i+1}. {task}")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added!")

def complete_task():
    view_tasks()
    if len(tasks) == 0:
        return
    num = input("Enter task number to mark as complete: ")
    if num.isdigit() and 1 <= int(num) <= len(tasks):
        index = int(num) - 1
        tasks[index] = tasks[index] + " (Done)"
        save_tasks(tasks)
        print("Task marked as complete!")
    else:
        print("Invalid task number!")

def delete_task():
    view_tasks()
    if len(tasks) == 0:
        return
    num = input("Enter task number to delete: ")
    if num.isdigit() and 1 <= int(num) <= len(tasks):
        index = int(num) - 1
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Deleted: {removed}")
    else:
        print("Invalid task number!")

def main():
    while True:
        print("\n--- TO-DO LIST APP ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    main()
