# Beginner Task Tracker

tasks = []


def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks yet.\n")
    else:
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}")
        print()


while True:
    print("===== TASK TRACKER =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_tasks()

    elif choice == "2":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added!\n")

    elif choice == "3":
        show_tasks()

        if len(tasks) > 0:
            try:
                number = int(input("Enter task number to remove: "))
                removed = tasks.pop(number - 1)
                print(f'"{removed}" removed!\n')
            except:
                print("Invalid task number.\n")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.\n")