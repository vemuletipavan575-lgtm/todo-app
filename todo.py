def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return [task.strip() for task in file.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

tasks = load_tasks()

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append("[ ] " + task)
        save_tasks(tasks)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")

        if not tasks:
            print("No tasks found.")

        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

    elif choice == "3":
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

        number = int(input("Task number to complete: "))

        if 1 <= number <= len(tasks):
            task_text = tasks[number - 1][4:]

            tasks[number - 1] = "[✓] " + task_text

            save_tasks(tasks)

            print("Task marked as completed!")

    elif choice == "4":
        break

    else:
        print("Invalid choice")