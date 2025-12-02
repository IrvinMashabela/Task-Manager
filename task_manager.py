# ===== Importing external modules ===========
from datetime import datetime
import os

# ==== Login Section ====
def loading_users():
    users = {}
    try:
        with open('user.txt', 'r') as file:
            for line in file:
                if line.strip():
                    username, password = line.strip().split(',')
                    users[username.strip()] = password.strip()
    except FileNotFoundError:
        print("Error: user.txt file not found. Creating a new file.")
        with open('user.txt', 'w') as file:
            file.write("admin, admn\n")
        users = {"admin": "admn"}
    return users


def load_tasks():
    tasks = []
    try:
        with open('tasks.txt', 'r') as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        print("Error: tasks file not found. Add a task to create it.")
    return tasks


def save_tasks(tasks):
    with open('tasks.txt', 'w') as file:
        for task in tasks:
            file.write(task + '\n')


def reg_users(users, current_user):
    if current_user != "admin":
        print("Only an admin can register a new user.")
        return users

    print("\nRegister a new user")
    while True:
        new_login_username = input("Enter a new username: ")
        if new_login_username in users:
            print("Username already taken. Please choose another.")
            continue

        new_login_password = input("Enter your password: ")
        confirm_password = input("Please confirm your password: ")

        if new_login_password == confirm_password:
            users[new_login_username] = new_login_password
            with open('user.txt', 'a') as file:
                file.write(f"{new_login_username}, {new_login_password}\n")
            print("User has been successfully registered")
            return users
        else:
            print("Passwords are not a match")


def add_tasks(users):
    print("\n Add new task")
    while True:
        task_assignee = input("Who is this task assigned to? (Enter username): ")
        if task_assignee in users:
            break
        print("Sorry, that user doesn't exist.")

    title = input("What’s the title of the task? ")
    description = input("Can you provide a description of the task? ")
    due_date = input("When is the task due? (e.g., 10 Oct 2025): ")

    date_today = datetime.now().strftime("%d %b %Y")

    with open('tasks.txt', 'a') as file:
        file.write(f"{task_assignee}, {title}, {description}, {date_today}, {due_date}, No\n")

    print("Great! The task has been added successfully.")


def view_all():
    print("\n Here are all the tasks")
    tasks = load_tasks()

    if not tasks:
        print("Oops! No tasks found.")
    else:
        for i, task in enumerate(tasks, 1):
            parts = task.split(',')
            if len(parts) >= 6:
                print(f"\nTask {i}:")
                print(f"Assigned to: {parts[0].strip()}")
                print(f"Title: {parts[1].strip()}")
                print(f"Description: {parts[2].strip()}")
                print(f"Assigned date: {parts[3].strip()}")
                print(f"Due date: {parts[4].strip()}")
                print(f"Completed: {parts[5].strip()}")
                print("-" * 40)


def get_valid_task_number(max_task, message="Please enter the task number (or -1 to go back): "):
    try:
        choice = int(input(message))
        if choice == -1:
            return -1
        elif 1 <= choice <= max_task:
            return choice
        else:
            print(f"Enter a number between 1 and {max_task} or -1 to return.")
            return get_valid_task_number(max_task, message)
    except ValueError:
        print("Please enter a valid number.")
        return get_valid_task_number(max_task, message)


def view_mine(current_user):
    print(f"\n Tasks assigned to {current_user}")
    tasks = load_tasks()

    my_tasks = []
    for i, task in enumerate(tasks):
        if task.startswith(current_user + ','):
            my_tasks.append((i, task))

    if not my_tasks:
        print("No tasks assigned to you.")
        return

    for task_num, (orig_index, task) in enumerate(my_tasks, 1):
        parts = task.split(', ')
        if len(parts) >= 6:
            print(f"\nTask {task_num}:")
            print(f"Title: {parts[1]}")
            print(f"Description: {parts[2]}")
            print(f"Assigned date: {parts[3]}")
            print(f"Due date: {parts[4]}")
            print(f"Completed: {parts[5]}")
            print("-" * 40)

    choice = get_valid_task_number(len(my_tasks))
    if choice == -1:
        return

    selected_orig_index, selected_task = my_tasks[choice - 1]
    parts = selected_task.split(', ')

    if parts[5] == "Yes":
        print("This task has already been completed and cannot be edited.")
        return

    print("\nOptions for this task:")
    print("1. Mark as complete")
    print("2. Edit task")
    option = input("Choose option (1 or 2): ")

    if option == "1":
        parts[5] = "Yes"
        tasks[selected_orig_index] = ', '.join(parts)
        save_tasks(tasks)
        print("Task marked as complete!")

    elif option == "2":
        print("What do you wish to edit?")
        print("1. task_Assignee")
        print("2. Due date")
        edit_choice = input("Choose option (1 or 2): ")

        if edit_choice == "1":
            new_assignee = input("New assignee username: ")
            if new_assignee in users:
                parts[0] = new_assignee
                tasks[selected_orig_index] = ', '.join(parts)
                save_tasks(tasks)
                print("task_Assignee updated!")
            else:
                print("User not found!")

        elif edit_choice == "2":
            new_due_date = input("New due date (e.g., 10 Oct 2025): ")
            parts[4] = new_due_date
            tasks[selected_orig_index] = ', '.join(parts)
            save_tasks(tasks)
            print("Due date updated!")
        else:
            print("Invalid option!")


def view_completed(current_user):
    if current_user != "admin":
        print("Only admin can view completed tasks!")
        return

    print("\n=== COMPLETED TASKS ===")
    tasks = load_tasks()

    completed_tasks = [task for task in tasks if task.endswith(", Yes")]

    if not completed_tasks:
        print("No completed tasks found.")
    else:
        for i, task in enumerate(completed_tasks, 1):
            parts = task.split(', ')
            print(f"\nTask {i}:")
            print(f"Assigned to: {parts[0]}")
            print(f"Title: {parts[1]}")
            print(f"Description: {parts[2]}")
            print(f"Assigned date: {parts[3]}")
            print(f"Due date: {parts[4]}")
            print("-" * 40)


def delete_task(current_user):
    if current_user != "admin":
        print("Only admins allowed to delete tasks!")
        return

    print("\nDELETE TASK")
    tasks = load_tasks()

    if not tasks:
        print("No tasks to delete.")
        return

    for i, task in enumerate(tasks, 1):
        parts = task.split(', ')
        print(f"{i}. {parts[1]} (Assigned to: {parts[0]})")

    try:
        choice = int(input("Enter the task number you want to delete (or 0 to cancel): "))
        if choice == 0:
            return
        elif 1 <= choice <= len(tasks):
            del tasks[choice - 1]
            save_tasks(tasks)
            print("Task deleted successfully!")
        else:
            print("Oops! That task number isn't valid!")
    except ValueError:
        print("Please enter a valid number.")


def generate_reports():
    print("\nGenerating reports...")

    tasks = load_tasks()
    users = loading_users()

    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task.endswith(", Yes"))
    incomplete_tasks = total_tasks - completed_tasks

    overdue_tasks = 0
    for task in tasks:
        if task.endswith(", No"):
            parts = task.split(', ')
            due_date_str = parts[4]
            try:
                due_date = datetime.strptime(due_date_str, "%d %b %Y")
                if due_date < datetime.now():
                    overdue_tasks += 1
            except ValueError:
                pass

    incomplete_percentage = (incomplete_tasks / total_tasks * 100) if total_tasks > 0 else 0
    overdue_percentage = (overdue_tasks / total_tasks * 100) if total_tasks > 0 else 0

    with open('task_overview.txt', 'w') as file:
        file.write("TASK OVERVIEW REPORT\n")
        file.write("=" * 50 + "\n")
        file.write(f"Total tasks: {total_tasks}\n")
        file.write(f"Completed tasks: {completed_tasks}\n")
        file.write(f"Incomplete tasks: {incomplete_tasks}\n")
        file.write(f"Overdue tasks: {overdue_tasks}\n")
        file.write(f"Percentage incomplete: {incomplete_percentage:.1f}%\n")
        file.write(f"Percentage overdue: {overdue_percentage:.1f}%\n")

    with open('user_overview.txt', 'w') as file:
        file.write("USER OVERVIEW REPORT\n")
        file.write("=" * 50 + "\n")
        file.write(f"Total users: {len(users)}\n")
        file.write(f"Total tasks: {total_tasks}\n\n")

        for username in users:
            user_tasks = [task for task in tasks if task.startswith(username + ',')]
            total_user_tasks = len(user_tasks)

            user_percentage = (total_user_tasks / total_tasks * 100) if total_tasks > 0 else 0
            completed_user_tasks = sum(1 for task in user_tasks if task.endswith(", Yes"))
            incomplete_user_tasks = total_user_tasks - completed_user_tasks

            overdue_user_tasks = 0
            for task in user_tasks:
                if task.endswith(", No"):
                    parts = task.split(', ')
                    due_date_str = parts[4]
                    try:
                        due_date = datetime.strptime(due_date_str, "%d %b %Y")
                        if due_date < datetime.now():
                            overdue_user_tasks += 1
                    except ValueError:
                        pass

            if total_user_tasks > 0:
                completed_percentage = (completed_user_tasks / total_user_tasks * 100)
                incomplete_percentage = (incomplete_user_tasks / total_user_tasks * 100)
                overdue_percentage = (overdue_user_tasks / total_user_tasks * 100)
            else:
                completed_percentage = incomplete_percentage = overdue_percentage = 0

            file.write(f"USER: {username}\n")
            file.write(f"  Total tasks assigned: {total_user_tasks}\n")
            file.write(f"  Percentage of all tasks: {user_percentage:.1f}%\n")
            file.write(f"  Percentage completed: {completed_percentage:.1f}%\n")
            file.write(f"  Percentage incomplete: {incomplete_percentage:.1f}%\n")
            file.write(f"  Percentage overdue: {overdue_percentage:.1f}%\n")
            file.write("-" * 30 + "\n")

    print("Reports generated: task_overview.txt and user_overview.txt")


def display_statistics():
    if not (os.path.exists('task_overview.txt') and os.path.exists('user_overview.txt')):
        generate_reports()

    print("\nTASK STATISTICS")
    try:
        with open('task_overview.txt', 'r') as file:
            print(file.read())
    except FileNotFoundError:
        print("Task overview not available.")

    print("\n=== USER STATISTICS ===")
    try:
        with open('user_overview.txt', 'r') as file:
            print(file.read())
    except FileNotFoundError:
        print("User overview not available.")


# ===== Main Program ===========
users = loading_users()
logged_in = False
current_user = ""

while not logged_in:
    print("Login")
    username = input("Username: ")
    password = input("Password: ")

    if username in users:
        if users[username] == password:
            logged_in = True
            current_user = username
            print(f"Hello, {username}!")
        else:
            print("Incorrect password. Please try again.")
    else:
        print("Username not found.")

# === Main Menu Loop ===
while True:
    print("\nPlease select one of the following options:")
    print("r - Register a new user (admin only)")
    print("a - Add a task")
    print("va - View all tasks")
    print("vm - View my tasks")
    print("vc - View completed tasks (admin only)")
    print("d - Delete a task (admin only)")
    print("gr - Generate reports")
    print("ds - Display statistics")
    print("e - Exit")

    option = input(": ").lower()

    if option == "r":
        users = reg_users(users, current_user)
    elif option == "a":
        add_tasks(users)
    elif option == "va":
        view_all()
    elif option == "vm":
        view_mine(current_user)
    elif option == "vc":
        view_completed(current_user)
    elif option == "d":
        delete_task(current_user)
    elif option == "gr":
        generate_reports()
    elif option == "ds":
        display_statistics()
    elif option == "e":
        print("Goodbye!")
        break
    else:
        print("Invalid option, please try again.")

