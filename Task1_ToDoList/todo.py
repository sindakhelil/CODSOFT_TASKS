tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("Your list is empty.")
        else:
            print("\nYour tasks:")
            for i, task in enumerate(tasks, start=1):
                print(i, "-", task)

    elif choice == "3":
        if len(tasks) == 0:
            print("Your list is empty.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, "-", task)

            number = int(input("Enter task number to delete: "))
            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                print("Task deleted successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")