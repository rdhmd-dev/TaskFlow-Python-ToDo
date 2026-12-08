
import json
import os

# ==========================================
# TASKFLOW - PYTHON TO-DO MANAGER
# ==========================================

DATA_FILE = "tasks.json"

# In-memory database: a list of dictionaries
my_tasks = []


# ==========================================
# 1. LOAD TASKS FROM PERMANENT STORAGE
# ==========================================

def load_tasks():
    global my_tasks

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                my_tasks = json.load(file)

        except (json.JSONDecodeError, OSError):
            print("Warning: Could not load saved tasks.")
            my_tasks = []

    else:
        my_tasks = []


# ==========================================
# 2. SAVE TASKS TO PERMANENT STORAGE
# ==========================================

def save_tasks():
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(my_tasks, file, indent=4)

    except OSError:
        print("Error: Tasks could not be saved.")


# ==========================================
# 3. ADD A NEW TASK
# ==========================================

def add_task():
    print("\n========== ADD NEW TASK ==========")

    task_name = input("Enter your task: ").strip()

    if not task_name:
        print("Task cannot be empty!")
        return

    print("\nSelect Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_options = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    priority_choice = input("Choose priority (1-3): ").strip()

    if priority_choice not in priority_options:
        print("Invalid priority. Task not added.")
        return

    priority = priority_options[priority_choice]

    # Generate a unique task ID
    if my_tasks:
        task_id = max(task["id"] for task in my_tasks) + 1
    else:
        task_id = 1

    # Create a dictionary for the task
    new_task = {
        "id": task_id,
        "task": task_name,
        "priority": priority,
        "completed": False
    }

    # Store dictionary inside the list
    my_tasks.append(new_task)

    save_tasks()

    print("\nTask added successfully!")


# ==========================================
# 4. DISPLAY ALL TASKS
# ==========================================

def view_tasks():
    print("\n========== YOUR TASKS ==========")

    if not my_tasks:
        print("Your task list is currently empty.")
        return

    for index, task in enumerate(my_tasks, start=1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"\n{index}. {task['task']}")
        print(f"   ID: {task['id']}")
        print(f"   Priority: {task['priority']}")
        print(f"   Status: {status}")

    print("\n================================")


# ==========================================
# 5. MARK A TASK AS COMPLETED
# ==========================================

def complete_task():
    view_tasks()

    if not my_tasks:
        return

    try:
        task_id = int(input("\nEnter Task ID to complete: "))

        for task in my_tasks:

            if task["id"] == task_id:

                if task["completed"]:
                    print("This task is already completed.")
                else:
                    task["completed"] = True
                    save_tasks()
                    print("Congratulations! Task completed.")

                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid numerical ID.")


# ==========================================
# 6. DELETE A TASK
# ==========================================

def delete_task():
    view_tasks()

    if not my_tasks:
        return

    try:
        task_id = int(input("\nEnter Task ID to delete: "))

        for task in my_tasks:

            if task["id"] == task_id:

                confirmation = input(
                    f"Delete '{task['task']}'? (y/n): "
                ).strip().lower()

                if confirmation == "y":
                    my_tasks.remove(task)
                    save_tasks()
                    print("Task deleted successfully!")
                else:
                    print("Deletion cancelled.")

                return

        print("Task ID not found.")

    except ValueError:
        print("Please enter a valid numerical ID.")


# ==========================================
# 7. PRODUCTIVITY SUMMARY
# ==========================================

def show_summary():

    total_tasks = len(my_tasks)

    completed_tasks = sum(
        1 for task in my_tasks if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    if total_tasks > 0:
        progress = (completed_tasks / total_tasks) * 100
    else:
        progress = 0

    print("\n========== PRODUCTIVITY SUMMARY ==========")
    print(f"Total Tasks:     {total_tasks}")
    print(f"Completed:       {completed_tasks}")
    print(f"Pending:         {pending_tasks}")
    print(f"Completion Rate: {progress:.1f}%")
    print("===========================================")


# ==========================================
# 8. MAIN APPLICATION MENU
# ==========================================

def main():

    load_tasks()

    print("\n===================================")
    print("       WELCOME TO TASKFLOW")
    print("       PYTHON TO-DO MANAGER")
    print("===================================")

    while True:

        print("\n--------------- MENU ---------------")
        print("1. Add a New Task")
        print("2. View All Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete a Task")
        print("5. View Productivity Summary")
        print("6. Exit")
        print("------------------------------------")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            show_summary()

        elif choice == "6":
            save_tasks()
            print("\nThank you for using TaskFlow!")
            print("Your tasks have been saved.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-6.")


# ==========================================
# 9. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
