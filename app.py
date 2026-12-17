
print("STUDENT TASK MANAGER")
print("--------------------")

tasks = []
completed_tasks = []

while True:
    print("\n1. My Tasks")
    print("2. Add New Task")
    print("3. Completed Tasks")
    print("4. Pending Tasks")
    print("5. Mark Task as Completed")
    print("6. Delete Task")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nMy Tasks")
        for task in tasks:
            print("-", task, "(Pending)")
        for task in completed_tasks:
            print("-", task, "(Completed)")
        if not tasks and not completed_tasks:
            print("No tasks available")

    elif choice == "2":
        task = input("Enter task name: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "3":
        print("\nCompleted Tasks")
        for task in completed_tasks:
            print("-", task)
        if not completed_tasks:
            print("No completed tasks")

    elif choice == "4":
        print("\nPending Tasks")
        for task in tasks:
            print("-", task)
        if not tasks:
            print("No pending tasks")

    elif choice == "5":
        if not tasks:
            print("No pending tasks to complete")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

            number = int(input("Enter task number to complete: "))

            if 1 <= number <= len(tasks):
                completed = tasks.pop(number - 1)
                completed_tasks.append(completed)
                print("Task marked as completed!")
            else:
                print("Invalid task number")

    elif choice == "6":
        if not tasks:
            print("No pending tasks to delete")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

            number = int(input("Enter task number to delete: "))

            if 1 <= number <= len(tasks):
                deleted = tasks.pop(number - 1)
                print("Task deleted:", deleted)
            else:
                print("Invalid task number")

    elif choice == "7":
        print("Thank you!")
        break

    else:
        print("Invalid choice")



            