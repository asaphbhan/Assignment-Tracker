def view_assignments(assignments):
    if not assignments:
        print("No assignments found.")
        return

    print("\nID | Subject | Title | Deadline | Priority | Status")
    print("-" * 65)

    for assignment in sorted(assignments, key=lambda x: x.deadline):
        print(
            f"{assignment.assignment_id} | "
            f"{assignment.subject} | "
            f"{assignment.title} | "
            f"{assignment.deadline} | "
            f"{assignment.priority} | "
            f"{assignment.status}"
        )
        