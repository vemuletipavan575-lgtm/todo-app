tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

        with open("tasks.txt", "a") as file:
            file.write(task + "\n")

        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")

        try:
            with open("tasks.txt", "r") as file:
                for i, task in enumerate(file.readlines(), start=1):
                    print(f"{i}. {task.strip()}")

        except FileNotFoundError:
            print("No tasks found.")

    elif choice == "3":
        break

    else:
        print("Invalid choice")