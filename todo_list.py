tasks = []

def add_task():
    taskno = int(input("Enter the task number : "))
    task_to_do = input("Enter the task to do : ")

    task = {
        "taskno" : taskno,
        "task_to_do" : task_to_do
    }

    tasks.append(task)
    print("<--Task added successfully-->")

def display() :
    if(len(tasks) == 0) :
        print("NO tasks found")
    for task in tasks : 
        print(f"{task["taskno"]} . {task["task_to_do"]}")

def search() :
    value = int(input("Please enter the task number : "))
    check = True
    for task in tasks :
        if(value == task["taskno"]) :
            print("Task found!")
            print(f"{task["taskno"]} . {task["task_to_do"]}")
            check = False
    if(check == True) : 
        print("not found!")

if __name__ == "__main__" : 

    while True:
        print("===TODO LIST===")

        print("1.Add task")
        print("2.Display all tasks")
        print("3.search for a task")
        print("4.Exit")

        choice = int(input("Enter your choice: "))

        if(choice == 1) :
            add_task()

        if(choice == 2):
            display()

        if(choice == 3) :
            search()

        if(choice == 4) :
            print("Exit")
            break