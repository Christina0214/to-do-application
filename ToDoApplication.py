def welcome_message():
    print("=" * 30)
    print("Welcome to the Task Manager CLI(Command Line Interface!")
    print("=" * 30)
    
def display_menu():
    """Display the main menu options."""
    print("1. Add tasks")
    print("2. View tasks")
    print("3. Delete tasks")
    print("4. Quit the application")
    
def add_tasks(tasks):
    """Add a new task to the list."""
    task = input("Enter new task: ").strip()
    if task:
        tasks.append(task)
        print("Task added successfully.")
    else:
        print("Task cannot be empty.")
        
def view_tasks(tasks):
    """Display all tasks."""
    try:
        if not tasks:
            raise ValueError("No tasks available.")
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    except ValueError as e:
        print(f"{e}")
    finally:
        print("Finished viewing tasks.")


def delete_task(tasks):
    """Delete a task by its number."""
    try:
        if not tasks:
            raise ValueError("No tasks to delete.")

        view_tasks(tasks)
        choice = int(input("Enter the task number to delete: "))

        if choice < 1 or choice > len(tasks):
            raise IndexError("Task number does not exist.")

        removed_task = tasks.pop(choice - 1)
        print(f"Task '{removed_task}' deleted.")

    except ValueError:
        print("Please enter a valid number.")
    except IndexError as e:
        print(f"{e}")
    finally:
        print("Delete operation completed.")

def main():
    """Main application loop."""
    tasks = []
    welcome_message()

    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()

        try:
            if choice == "1":
                add_tasks(tasks)
            elif choice == "2":
                view_tasks(tasks)
            elif choice == "3":
                delete_task(tasks)
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                raise ValueError("Invalid menu option selected.")
        except ValueError as e:
            print(f"{e}")

main()