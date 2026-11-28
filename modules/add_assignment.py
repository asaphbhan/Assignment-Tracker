from datetime import datetime
from .assignment import Assignment


def add_assignment(assignments):
    subject = input("Enter subject: ").strip()
    title = input("Enter assignment title: ").strip()

    while True:
        deadline = input("Enter deadline (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(deadline, "%d-%m-%Y")
            break
        except ValueError:
            print("Invalid date format.")

    while True:
        priority = input("Enter priority (Low/Medium/High): ").strip().capitalize()

        if priority in ["Low", "Medium", "High"]:
            break

        print("Invalid priority.")

    new_id = max(
        [assignment.assignment_id for assignment in assignments],
        default=0
    ) + 1

    assignment = Assignment(
        new_id,
        subject,
        title,
        deadline,
        priority
    )

    assignments.append(assignment)

    print("Assignment added successfully.")