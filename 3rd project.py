# tasks.py
tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def list_tasks():
    for idx, task in enumerate(tasks, 1):
        print(f"{idx}. {task}")

def remove_task(index):
    if 0 < index <= len(tasks):
        removed = tasks.pop(index-1) 
        print(f"removed: {removed}")
    else:
        print("Invalid index")

# main.py


def main():
    while True:
        action = input("Add/List/Remove/Exit:").lower()
        if action == "add":
            task = input("Enter task:")
            add_task(task)
        elif action == "list":
            list_tasks()  
        elif action == "remove":
            index = int(input("Enter task number to remove:"))
            remove_task(index)
        elif action == "exit":
            break
        else:
            print("Invalid action")

if __name__ == "__main__":
    main()                    

