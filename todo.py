TASKS_FILE='tasks.txt'
def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def add(tasks):
    task=input("enter your task").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("task added successfully")
    else:
        print("Task can not be empty")
    
def remove(tasks):
    view(tasks)
    t=int(input("enter task number to remove"))
    if 0<=t<len(tasks):
        removed=tasks.pop(t)
        save_tasks(tasks)
        print(f"Removed task:{removed}")
    else:
        print("Invalid task number")
    
def view(tasks):
    if not tasks:
        print("\n no tasks found")
    else:
        print("\n your To-Do List")
        for i,task in enumerate(tasks,start=1):
            print(f"{i}.{task}")
        
def menu():
    tasks = load_tasks()
    while True:
        print("/n To-Do List Menu /n")
        print("1.add task")
        print("2.remove task")
        print("3.view tasks")
        print("4.Exit")
        ch=input("choose your choice(1/2/3/4)")
        if ch=='1':
             add(tasks)
        elif ch=='2':
             remove(tasks)
             
        elif ch=='3':
            view(tasks)
        elif ch=='4':
            print("Exiting....")
            break
        else:
            print("choose correct choice from 1 to 4")
menu()
            
               
