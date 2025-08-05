
def load_tasks(fname="tasks.txt"):
    try:
        file=open(fname,"r")
        tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks, fname="tasks.txt"):
    file=open(fname,"w")
    for task in tasks:
        file.write(task + "\n")

def view_tasks(tasks):
    if not tasks:
        print("✅ No tasks in your to-do list.")
    else:
        print("\n📝 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print()

def add_task(tasks):
    task = input("Enter the task to add: ").strip()
    if task:
        tasks.append(task)
        print("✅ Task added successfully.")
    else:
        print("⚠️ Empty task not added.")

def remove_task(tasks):
    view_tasks(tasks)
    try:
        task_num = int(input("Enter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"✅ Task '{removed}' removed successfully.")
        else:
            print("⚠️ Invalid task number.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def main():
    tasks = load_tasks()

    while True:
        print("\n==== To-Do List Menu ====")
        choice = input("Enter your choice (1-4): \n 1.Add tasks,\n2.view Tasks,\n 3.Remove Tasks\n 4.exit\n")
        if choice == '1':
            add_task(tasks)
            save_tasks(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            remove_task(tasks)
            save_tasks(tasks)
        elif choice == '4':
            save_tasks(tasks)
            print("👋 Goodbye! Your tasks are saved.")
            break
        else:
            print("⚠️ Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
