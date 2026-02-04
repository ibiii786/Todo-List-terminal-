list = []
while(True):
    print("----------TO DO LIST----------\n\n")
    print("SELECT ANY OF THE FOLLOWING OPTIONS\n")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    option = int(input("Enter Your Choice: "))
    if option == 1:
        for index, value in enumerate(list, start = 1):
            print(f"{index}: {value}")
    elif option == 2: 
        task = input("Add your tasks: ")
        list.append(task)
                
    elif option == 3:
        del_task = int(input("Enter the number of the task you would like to delete: "))
        list.pop(del_task - 1)
    if option == 4:
        exit("Exiting the program...")