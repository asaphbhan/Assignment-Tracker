from datetime import date


def show_upcoming(assignments):
    today = date.today()

    upcoming = [
        assignment for assignment in assignments
        if assignment.status == "Pending"
        and assignment.deadline >= today
    ]

    upcoming.sort(key=lambda x: x.deadline)

    if not upcoming:
        print("No upcoming deadlines.")
        return

    for assignment in upcoming:
        days = (assignment.deadline - today).days

        if days == 0:
            remaining = "Due today"
        elif days == 1:
            remaining = "1 day remaining"
        else:
            remaining = f"{days} days remaining"

        print(
            f"{assignment.assignment_id} | "
            f"{assignment.subject} | "
            f"{assignment.title} | "
            f"{assignment.deadline} | "
            f"{remaining}"
        )


def show_overdue(assignments):
    today = date.today()

    overdue = [
        assignment for assignment in assignments
        if assignment.status == "Pending"
        and assignment.deadline < today
    ]

    if not overdue:
        print("No overdue assignments.")
        return

    for assignment in overdue:
        days = (today - assignment.deadline).days

        print(
            f"{assignment.assignment_id} | "
            f"{assignment.subject} | "
            f"{assignment.title} | "
            f"{assignment.deadline} | "
            f"{days} days overdue"
        )
        