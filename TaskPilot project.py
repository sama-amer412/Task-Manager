import json
import os
import random
from datetime import datetime

quotes = [
    "Great job! Keep it up! 🌟",
    "You're one step closer to success 💪",
    "Small steps every day lead to big changes!",
    "Discipline is choosing between what you want now and what you want most.",
    "Done is better than perfect!",
]

DATA_FILE = ""
current_data = {}

def load_data():
    global current_data
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                current_data = json.load(f)
            except json.JSONDecodeError:
                current_data = {}
    else:
        current_data = {}

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(current_data, f, indent=4)

def main_menu():
    global DATA_FILE
    while True:
        print("\n----Lists Menu----")
        print('1. Shopping')
        print('2. Studying')
        choice = input('Choose an option:  ')

        if choice == '1':
            DATA_FILE = "shopping.json"
            shopping_category()
        elif choice == '2':
            DATA_FILE = "study.json"
            study_menu()
        else:
            print("Invalid choice.")

#--------------- Study Section --------------
def study_menu():
    load_data()
    while True:
        print("\n--- Study Menu ---")
        print("1. View Subjects")
        print("2. Add Subject")
        print("3. Delete Subject")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            view_subjects()
        elif choice == "2":
            add_subject()
        elif choice == "3":
            delete_subject()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

def view_subjects():
    if not current_data:
        print("No subjects added yet.")
        return
    print("\nSubjects:")
    for i, subject in enumerate(current_data, start=1):
        print(f"{i}. {subject}")
    try:
        choice = int(input("Select a subject: ")) - 1
        subject_list = list(current_data.keys())
        if 0 <= choice < len(subject_list):
            subject_menu(subject_list[choice])
        else:
            print("Invalid subject number.")
    except ValueError:
        print("Invalid input.")

def add_subject():
    name = input("Enter subject name: ")
    if name in current_data:
        print("Subject already exists.")
    else:
        current_data[name] = []
        save_data()
        print(f"Added subject: {name}")

def delete_subject():
    name = input("Enter subject name to delete: ")
    if name in current_data:
        del current_data[name]
        save_data()
        print(f"Deleted subject: {name}")
    else:
        print("Subject not found.")

def subject_menu(subject):
    while True:
        print(f"\n--- {subject} Menu ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5.  past due tasks")
        print("6. tasks due to today ")
        print("7. Back")
        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks(subject)
        elif choice == "2":
            add_task(subject)
        elif choice == "3":
            delete_task(subject)
        elif choice == "4":
            mark_task_done(subject)
            print(random.choice(quotes))
        elif choice == "5":
            delayed_task(subject)
        elif choice == "6":
            today_dashboard(subject)
        elif choice == "7":
            break
        else:
            print("Invalid choice.")
#---------- Shopping Section ----------
def shopping_category():
    while True:
        print('\nChoose your shopping category:')
        print('1. Grocery')
        print('2. Personal')
        print('3. Stationary')
        print('4. Back')
        choice = input('Enter your choice: ')

        if choice == '1':
            shopping_menu('grocery')
        elif choice == '2':
            shopping_menu('personal')
        elif choice == '3':
            shopping_menu('stationary')
        elif choice == '4':
            break
        else:
            print('Invalid choice.')

def shopping_menu(category):
    load_data()
    if category not in current_data:
        current_data[category] = []

    while True:
        print(f'\n*--- {category} Shopping List ---*')
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5.  past due tasks")
        print("6. tasks due to today ")
        print("7. Back")
        choice = input("Choose an option: ")

        if choice == "1":
            view_tasks(category)
        elif choice == "2":
            add_task(category)
        elif choice == "3":
            delete_task(category)
        elif choice == "4":
            mark_task_done(category)
        elif choice == "5":
            delayed_task(category)
        elif choice == "6":
            today_dashboard(category)
        elif choice == "7":
            save_data()
            break
        else:
            print("Invalid choice.")

#---------- Task Management ----------
def view_tasks(subject):
    tasks = current_data.get(subject, [])
    if not tasks:
        print("No tasks yet.")
        return False
    else:
        c=0
        for i, task in enumerate(tasks, start=1):
            status = "✅" if task['done'] else "❌"
            print(f"{i}. {task['name']} Priority:[{task['priority']}] Deadline:[{task['deadline']}] Created:[{task['created_at']}] [{status}]  ")
            if  not task['done']:
                c+=1

        return c

def priority(task_name):
    print(f"Choose priority for '{task_name}':")
    print("1 - HIGH | 2 - AVERAGE | 3 - LOW")
    choice = input("Choose priority number: ")
    if choice == '1':
        return "HIGH"
    elif choice == '2':
        return "AVERAGE"
    elif choice == "3":
        return "LOW"
    else:
        print("Invalid input. Defaulting to LOW.")
        return "LOW"

def add_task(subject):
    name = input("Enter task name: ")
    for x in current_data[subject]:
      if x['name']==name:
        print("this task is already exist")
        return
    task_priority = priority(name)
    deadline = input("Enter deadline (in the form of [month-day-year]) or leave blank: ")
    try:
        if deadline:
            datetime.strptime(deadline, "%m-%d-%Y")  # Validate format
    except ValueError:
        print("Invalid format. Deadline skipped.")
        deadline = ""
    ##########################
    created_at = datetime.now().strftime("%m-%d-%Y")

    new_task = {
        "name": name,
        "done": False,
        "priority": task_priority,
        "created_at": created_at,
        "deadline": deadline
    }

    current_data[subject].append(new_task)
    save_data()
    print(f"Added task: {name} (priority: {task_priority})")


def delete_task(subject):
    continue_or_not=view_tasks(subject)
    tasks=current_data.get(subject,[])
    if continue_or_not == False:
        return
    try:
        index = int(input("Enter task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks[index]
            tasks.remove(removed)
            save_data()
            print(f"Deleted task: {removed['name']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

def mark_task_done(subject):
    tasks=current_data.get(subject,[])
    continue_or_not= view_tasks(subject)
    if continue_or_not == False:
        return
    try:
        while True:
            index = int(input("Task number to mark as done: ")) - 1
            if 0 <= index < len(tasks) and tasks[index]["done"] == False:
                tasks[index]["done"] = True
                save_data()
                print(f"Marked '{tasks[index]['name']}' as done.")
                break
            elif tasks[index]["done"]:
                print("this task is already done")
            else:
                print("Invalid task number.Try again!")
    except ValueError:
        print("Invalid input.")

def delayed_task(subject):
    tasks = current_data.get(subject, [])
    today = datetime.today().date()
    found = False
    print(f"\n--- Delayed Tasks in [{subject}] ---")
    for index, task in enumerate(tasks, start=1):
        deadline_str = task.get("deadline", "")
        if not deadline_str:
            continue
        try:
            deadline_date = datetime.strptime(deadline_str,"%m-%d-%Y").date()
            if deadline_date < today and not task["done"]:
                found = True
                status = "[❌]"
                print(f"{index}. {task['name']} Priority:[{task['priority']}] Deadline:[{task['deadline']}] Created:[{task['created_at']}] {status}")
        except ValueError:
            continue  # skip tasks with invalid date format
    if not found:
        print("There are no delayed tasks.")
def today_dashboard(subject):
    tasks = current_data.get(subject, [])
    today = datetime.today().date()
    found = False
    print(f"\n--- Today dashboard [{subject}] ---")
    for index, task in enumerate(tasks, start=1):
        deadline_str = task.get("deadline", "")
        if not deadline_str:
            continue
        try:
            deadline_date = datetime.strptime(deadline_str,"%m-%d-%Y").date()
            if deadline_date == today and not task["done"]:
                found = True
                status = "[❌]"
                print(
                    f"{index}. {task['name']} Priority:[{task['priority']}] Created:[{task['created_at']}] {status}")
        except ValueError:
            continue  # skip tasks with invalid date format
    if not found:
        print("enjoy your day! There are no tasks that has deadline today.")


# Run the app

main_menu()