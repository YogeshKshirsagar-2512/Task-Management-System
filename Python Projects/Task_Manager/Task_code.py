task_list = []
task_completed = set()

def add_task():
    task = input("Enter your new Task : ")
    task_list.append(task)
    print()

def view_task():
    if not task_list:
        print("Task_list is Empty.")
    for idx, task in enumerate(task_list, start=1):
        status = "Completed✅" if task in task_completed else "Pending..."
        print(f"{idx}. {task} ---> {status}")
    print() 

def  mark_completed():
    task_num = int(input("Enter task_num to mark as Completed : "))
    if 1 <= task_num <= len(task_list):
        task = task_list[task_num-1]
        task_completed.add(task)
        print(f"<{task}> marked as Completed Successfully!")
    else :
        print("Invalid task number !")
    print()

def delete_task():
    task_num = int(input("Enter task_num to delete that task : "))
    if 1 <= task_num <= len(task_list):
        task = task_list[task_num-1]
        task_list.pop(task_num-1)
        task_completed.discard(task)
        print(f"<{task}> deleted Successfully!")
    else :
        print("Invalid task number !")


def main():

    print("""
    ===== Task Manager =====\n
    press following nums to perfrom actions\n
    \n
    press 1 (add task)
    press 2 (view task)
    press 3 (marked as completed for a task)
    press 4 (deleted task)
    press 5 (exit)
    \n""")

  

    while True :
        choice = int(input("Which action do you want perfrom : "))
        if choice == 1 :
            add_task()
        elif choice == 2 :
            view_task()
        elif choice == 3 :
            mark_completed()
        elif choice == 4 :
            delete_task()
        elif choice == 5 :
            print("Bye.")
            break
        else :
            print("Invalid Action number, Try Again....")

main()