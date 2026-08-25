# To do list app
# 1. Add a new task
# 2. Mark a task as completed
# 3. Delete a task
# 4. View all tasks
# 4. Exit the program


tasks = []
print("Welcome to the To-Do List App!")

while True:
    print("\nChoose an option:")
    print("1. Add a new task")#نطلب اضافة المهمة
    print("2. Mark a task as completed")#نطلب اكمال المهمة
    print("3. Delete a task")#نطلب حذف المهمة
    print("4. View all tasks")#نطلب عرض جميع المهام
    print("5. Exit the program")#نطلب الخروج
    print("-------------------")
    print("-------------------")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter the task: ")
        tasks.append(task)
        #نطلب اضافة المهمة
        print("Task added successfully!")
    elif choice == "2":
        #نطلب اكمال المهمة
        task = input("Enter the task to mark as completed: ")
        if task in tasks:
            tasks.remove(task)
            print("Task marked as completed!")
        else:
            print("Task not found!")
    elif choice == "3":
        #نطلب حذف المهمة
        task = input("Enter the task to delete: ")
        if task in tasks:
            tasks.remove(task)
            print("Task deleted successfully!")
        else:
            print("Task not found!")
    elif choice == "4":
        #نطلب عرض جميع المهام
        print("All tasks:")
        for task in tasks:
            print(task)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")