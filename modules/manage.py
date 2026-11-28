def mark_completed(assignments):
    try:
        assignment_id = int(input("Enter assignment ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    for assignment in assignments:
        if assignment.assignment_id == assignment_id:
            assignment.status = "Completed"
            print("Assignment marked as completed.")
            return

    print("Assignment not found.")


def delete_assignment(assignments):
    try:
        assignment_id = int(input("Enter assignment ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    for assignment in assignments:
        if assignment.assignment_id == assignment_id:
            assignments.remove(assignment)
            print("Assignment deleted successfully.")
            return

    print("Assignment not found.")
    