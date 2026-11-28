def search_assignments(assignments):
    keyword = input("Enter subject or title to search: ").strip().lower()

    results = [
        assignment for assignment in assignments
        if keyword in assignment.subject.lower()
        or keyword in assignment.title.lower()
    ]

    if not results:
        print("No matching assignments found.")
        return

    print("\nSearch Results")
    print("-" * 65)

    for assignment in results:
        print(
            f"{assignment.assignment_id} | "
            f"{assignment.subject} | "
            f"{assignment.title} | "
            f"{assignment.deadline} | "
            f"{assignment.priority} | "
            f"{assignment.status}"
        )
        