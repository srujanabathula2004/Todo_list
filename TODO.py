import os
TODO_FILE="todo.txt"
def load_tasks():
    if not os.path.exists(TODO_FILE):
        return []
    
    
    with open(TODO_FILE, "r") as file: 
        return [task.strip() for task in file.readlines()]

def save_tasks(tasks):
     with  open(TODO_FILE,'w') as file:
       for task in tasks:
          file.write(task+'\n')

def add_task():
    task=input("Enter the task:")
    tasks= load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added")

def view_tasks():
    tasks=load_tasks()
    if not tasks:
        print("No tasks")
    else:
        print("your todo list")
        for i,task in enumerate(tasks,1):
            print(i,".",task)


def update_task():
    view_tasks()
    tasks=load_tasks()
    
    try :
        index=int(input("Enter the task:"))-1
        if 0<=index<len(tasks):

           newtask=input("TASK:")
           tasks[index]=newtask
           save_tasks(tasks)
           print("Tasks Updated")
        else:
            print("invalid number")
    except ValueError:
        print("Enter valid task number")

def delete_task():
    view_tasks()
    tasks=load_tasks()
    try :
        index=int(input("Enter the task:"))-1
        if 0<=index<len(tasks):
           tasks.pop(index)
           save_tasks(tasks)
           print("Task Deleted")

        else:
           print("Invalid Task")
    except ValueError:
        print("Enter valid task number:")

def main():
    while(True):
        print("Todo List")
        print("1.view task")
        print("2.add task")
        print("3.update task")
        print("4.delete task")
        print("5.EXIT")
        choice = input("Enter number:")
        if choice=='1':
            view_tasks()
        elif choice=='2':
            add_task()
        elif choice=='3':
            update_task()
        elif choice=='4':
            delete_task()
        elif choice=='5':
            print("cheers")
            break
        else:
            print("Enter Valid Number")
    
if __name__ =="__main__":
    main()
    







    
