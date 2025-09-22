# todo.py

TASK_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from the text file into a list."""
    try:
        with open(TASK_FILE, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        tasks = []
    return tasks

def save_tasks(tasks):
    """Save tasks from the list into the text file."""
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter a new task: ").strip()
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{task}' added!")

def remove_task():
    view_tasks()
    try:
        task_no = int(input("\nEnter the task number to remove: "))
        tasks = load_tasks()
        removed = tasks.pop(task_no - 1)
        save_tasks(tasks)
        print(f"Task '{removed}' removed!")
    except (ValueError, IndexError):
        print("Invalid task number.")

def main():
    while True:
        print("\n--- To-Do CLI ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
