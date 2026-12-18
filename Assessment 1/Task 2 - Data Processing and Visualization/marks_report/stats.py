"""Average calculations for student marks."""


def average_marks(students):
    """Return the mean of the students' marks, or None if empty."""
    if not students:
        return None
    return sum(student["marks"] for student in students) / len(students)
