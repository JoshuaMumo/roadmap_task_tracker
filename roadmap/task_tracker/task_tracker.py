from datetime import date, datetime
from pathlib import Path
import json

FILE = Path("task.json")

def add_task(task_add, task_description):

    loaded_tasks = list_all_tasks()

    for task in loaded_tasks:
        count = len(task)
        


    tasks ={"task_id":count,
            "task":task_add,
            "task_description":task_description,
            "task_status":"todo",
            "createdAt": datetime.now().isoformat(timespec="seconds"),
            "updatedAt":datetime.now().isoformat(timespec="seconds"),
            }
    loaded_tasks.append(tasks)

    write_task(loaded_tasks)

    print(list_all_tasks()) 

    return tasks

def update_task(task_id):
    loaded_tasks = list_all_tasks()

    for task in loaded_tasks:
        if task["task_id"]  == task_id:
            task["updatedAt"] = datetime.now().isoformat(timespec="seconds")
            write_task(task)

    print(list_all_tasks())

    return loaded_tasks

def delete_task():
    loaded_tasks = list_all_tasks()

    print(loaded_tasks)

    print()

    task_id = input("Enter id to delete\n")

    for task in loaded_tasks:
        if task["task_id"] != task_id:
            remaining = write_task(task)
            print(remaining)
    return remaining


def write_task(loaded_task):

    with open("task.json","w",encoding="utf-8") as file:
        updated_task = json.dump(loaded_task, file, indent=4)

    return updated_task

def list_all_tasks():
    if not FILE.exists():
        return []
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []
    if isinstance(data, dict):     
        return [data] if data else []
    return data if isinstance(data, list) else []
    
def list_all_tasks_done():

    loaded_data = list_all_tasks()

    if loaded_data["task_status"] == "todo":
        print(loaded_data)

    else:
        print("No tasks done")

def list_all_tasks_not_done():

    loaded_data = list_all_tasks()

    if loaded_data["task_status"] == "not_done":
        print(loaded_data)
    else:
        print("No tasks not done")


def list_all_tasks_in_progress():

    loaded_data = list_all_tasks()


    if loaded_data["task_status"] == "in_progress":
        print(loaded_data)
    else:
        print("No tasks in progress")


def main():

    while True:

        print("Task Tracker\n")
        print("1. list all tasks ")
        print("2. add task ")
        print("3. update task")
        print("4. delete tasks ")
        print("5. list all tasks done")
        print("6. list all tasks not done")
        print("7. list all tasks in progress")
        print()
        user_input = input("choose number: \n")

        if user_input.strip().lower() in ("exit","quit"):
            break

        elif user_input == "1":
            print(list_all_tasks())
            print()

        elif user_input == "2":
            task_add = input("Add task: \n")
            task_description = input("Description: \n")
            add_task(task_add, task_description)
            print()
          
        elif user_input == "3":
            task_id =input("Update task: \n")
            update_task(task_id)
            print()

        elif user_input == "4":
            delete_task()
            print()

        elif user_input == "5":
            list_all_tasks_done()
            print()

        elif user_input == "6":
            list_all_tasks_not_done()
            print()

        elif user_input == "7": 
            list_all_tasks_in_progress()
            print()
       
        else:
            print("Choose number between 1 and 7")
            print()


main()

