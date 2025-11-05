# Task Management Application
import sys
def task():
    tasks_list = []
    print("----Welcome to the Task Management App-----")
    total_tasks = int(input("Enter the number of tasks you want to add: ")) # Get number of tasks from user
    for i in range(1,total_tasks +1):
        task_name = input(f"Enter task {i}: ")  # Get each task from user
        tasks_list.append(task_name)

    print(f"Today's Tasks are ={tasks_list}")  # Display all tasks

    while True:
        operetion = int(input(" Enter a your option \n 1-Add\n 2-Update\n 3-Delete\n 4-View\n 5-Exit\n  Choose an operation: ")) # Get operation from user
        if operetion == 1:
            new_task = input("Enter the task to add: ")  # Get new task from user
            tasks_list.append(new_task)
            print(f"Task '{new_task}' has been successfully added .")

        elif operetion == 2:
            update_task = input("Enter the task to update: ")  # Get task to update from user
            if update_task in tasks_list:
                up_task = input("Enter the new task: ")  # Get new task from user
                index = tasks_list.index(update_task)
                tasks_list[index] = up_task
                print(f"Task '{update_task}' has been successfully updated to '{up_task}'.")

        elif operetion == 3:
            delete_task = input("which task do you want to delete?: ")  # Get task to delete from user
            if delete_task in tasks_list:
                tasks_list.remove(delete_task)
                print(f"Task '{delete_task}' has been successfully deleted.")      
            else:
                print(f"Task {delete_task} not found in the list.")

        elif operetion == 4:
            print(f"total tasks for today are : {tasks_list}")

        elif operetion == 5:
            print("Exiting the Task Management App. Goodbye!")
            break            

        else:
            print("Invalid operation. Please try again.")
task()