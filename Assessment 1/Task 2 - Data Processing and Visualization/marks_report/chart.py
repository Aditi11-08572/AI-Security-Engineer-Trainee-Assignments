"""Render a bar chart of student marks with matplotlib."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def save_bar_chart(students, output_path, average=None):
    """Save a bar chart of student marks to *output_path*."""
    names = [student["name"] for student in students]
    marks = [student["marks"] for student in students]

    figure, axis = plt.subplots(figsize=(8, 5))
    bars = axis.bar(names, marks, color="#4C78A8")

    for bar, mark in zip(bars, marks):
        axis.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{mark:g}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    if average is not None:
        axis.axhline(
            average,
            color="#E45756",
            linestyle="--",
            linewidth=1.5,
            label=f"Average: {average:.1f}",
        )
        axis.legend()

    axis.set_title("Student Marks")
    axis.set_xlabel("Student")
    axis.set_ylabel("Marks")
    axis.set_ylim(0, 105)
    axis.tick_params(axis="x", rotation=30)
    figure.tight_layout()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_path, dpi=150)
    plt.close(figure)
    return output_path
