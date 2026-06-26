# -----------------------------
# To-Do List Application
# -----------------------------

# Storage list
tasks = []


# -----------------------------
# Function: Show Menu
# -----------------------------
def show_menu():
    print("--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")


# -----------------------------
# Function: Add Task
# -----------------------------
def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added!")


# -----------------------------
# Function: View Tasks
# -----------------------------
def view_tasks():
    if not tasks:
        print("Task list is empty. Please add a task!")
        print("Returning to menu...")
        return

    print("Your Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


# -----------------------------
# Function: Delete Task
# -----------------------------
def delete_task():
    try:
        if not tasks:
            print("Task list is empty." )
            print("Returning to menu...")
            return

        view_tasks()
        choice = int(input("Enter the task number to delete: "))
        tasks.pop(choice - 1)
        print("Task deleted!")

    except ValueError:
        print("Invalid input. Please enter a task number.")

    except IndexError:
        print("Task number does not exist.")

    finally:
        print("Returning to menu...")


# -----------------------------
# Main Application Loop
# -----------------------------
def main():
    print("Welcome to your To-Do List App!")

    while True:
        show_menu()

        choice = input(" Choose an option: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid input.")
            print("Returning to menu...")

# Run the program
main()
