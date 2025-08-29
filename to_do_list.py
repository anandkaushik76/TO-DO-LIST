task_list=[]

def add_task():
    enter_task=input("Enter Task:")
    task_list.append(enter_task)

def remove_task():
    remove_task=input("Enter Task To Remove:")
    if remove_task in task_list:
        task_list.remove(remove_task)
    else:
        print("Task Does not Exist!")

def show_task():
   
    print(task_list)
while True:
    print("                      ********** TO DO LIST **********")
    print("# Menu #")
    print("1.Add Some Tasks")
    print("2.Remove Task(s)")
    print("3.Show The Tasks")
    print("4.Exit")
    ch=int(input("enter the choice:"))
    if ch==1:
        add_task()
    elif ch==2:
        remove_task()
    elif ch==3:
        show_task()
    elif ch==4:
        break
    else:
        print("Invalid Choice, Try Again!")
