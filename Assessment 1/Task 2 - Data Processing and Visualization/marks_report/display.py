"""Console formatting for the marks report."""


def format_students(students, average):
    """Return a printable table of students and the average marks."""
    lines = ["Student".ljust(22) + "Marks", "-" * 28]
    for student in students:
        lines.append(student["name"].ljust(22) + f"{student['marks']:g}")
    lines.append("-" * 28)
    if average is not None:
        lines.append("Average".ljust(22) + f"{average:.1f}")
    return "\n".join(lines)
