import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(name):
    tasks = load_tasks()
    tasks.append({'name': name, 'completed': False})
    save_tasks(tasks)
    print(f"✅ Task '{name}' added.")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("📭 No tasks found.")
        return
    print("\n🗂️ Your Tasks:")
    for idx, task in enumerate(tasks, start=1):
        status = "✔" if task["completed"] else "✖"
        print(f"{idx}. {task['name']} [{status}]")

def complete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        save_tasks(tasks)
        print(f"🟢 Task '{tasks[index]['name']}' marked as complete.")
    else:
        print("⚠️ Invalid task number.")

def delete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"🗑️ Task '{removed['name']}' deleted.")
    else:
        print("⚠️ Invalid task number.")

def show_menu():
    print("\n📋 To-Do List Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

def main():
    while True:
        show_menu()
        choice = input("👉 Enter your choice: ")
        if choice == '1':
            name = input("🔤 Task name: ")
            add_task(name)
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            list_tasks()
            try:
                index = int(input("✅ Task number to mark complete: ")) - 1
                complete_task(index)
            except ValueError:
                print("⚠️ Please enter a valid number.")
        elif choice == '4':
            list_tasks()
            try:
                index = int(input("🗑️ Task number to delete: ")) - 1
                delete_task(index)
            except ValueError:
                print("⚠️ Please enter a valid number.")
        elif choice == '5':
            print("👋 Goodbye!")
            break
        else:
            print("🚫 Invalid choice. Try again.")

if __name__ == "__main__":
    main()