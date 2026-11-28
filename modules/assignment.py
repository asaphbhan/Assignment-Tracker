from datetime import datetime


class Assignment:
    def __init__(self, assignment_id, subject, title, deadline, priority):
        self.assignment_id = assignment_id
        self.subject = subject
        self.title = title
        self.deadline = datetime.strptime(deadline, "%d-%m-%Y").date()
        self.priority = priority
        self.status = "Pending"

    def to_dict(self):
        return {
            "id": self.assignment_id,
            "subject": self.subject,
            "title": self.title,
            "deadline": self.deadline.strftime("%d-%m-%Y"),
            "priority": self.priority,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        assignment = cls(
            data["id"],
            data["subject"],
            data["title"],
            data["deadline"],
            data["priority"]
        )
        assignment.status = data["status"]
        return assignment