tasks = []

def show_tasks():
    print("\nYour To-Do List:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"✅ Task '{task}' added!")

def remove_task():
    try:
        show_tasks()
        task_num = int(input("Enter task number to remove: "))
        tasks.pop(task_num - 1)
        print("🗑️ Task removed successfully.")
    except (ValueError, IndexError):
        print("⚠️ Invalid input! Please try again.")

while True:
    print("\n1. Add Task\n2. View Tasks\n3. Remove Task\n4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
