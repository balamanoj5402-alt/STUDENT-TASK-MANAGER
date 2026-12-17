
print("STUDENT TASK MANAGER")
print("--------------------")

while True:
    print("\n1. My Tasks")
    print("2. Add New Task")
    print("3. Completed Tasks")
    print("4. Pending Tasks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("My Tasks")

    elif choice == "2":
        task = input("Enter task name: ")
        print("Task added successfully:", task)

    elif choice == "3":
        print("Completed Tasks")

    elif choice == "4":
        print("Pending Tasks")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
