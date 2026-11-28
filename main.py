from modules.storage import load_assignments, save_assignments
from modules.add_assignment import add_assignment
from modules.view_assignment import view_assignments
from modules.search import search_assignments
from modules.deadline import show_upcoming, show_overdue
from modules.manage import mark_completed, delete_assignment


def display_menu():
    print("\n===== ASSIGNMENT DEADLINE TRACKER =====")
    print("1. Add Assignment")
    print("2. View Assignments")
    print("3. Search Assignment")
    print("4. Mark Assignment Completed")
    print("5. Delete Assignment")
    print("6. Show Upcoming Deadlines")
    print("7. Show Overdue Assignments")
    print("8. Exit")


def main():
    assignments = load_assignments()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_assignment(assignments)
            save_assignments(assignments)

        elif choice == "2":
            view_assignments(assignments)

        elif choice == "3":
            search_assignments(assignments)

        elif choice == "4":
            mark_completed(assignments)
            save_assignments(assignments)

        elif choice == "5":
            delete_assignment(assignments)
            save_assignments(assignments)

        elif choice == "6":
            show_upcoming(assignments)

        elif choice == "7":
            show_overdue(assignments)

        elif choice == "8":
            save_assignments(assignments)
            print("Thank you for using Assignment Deadline Tracker.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()