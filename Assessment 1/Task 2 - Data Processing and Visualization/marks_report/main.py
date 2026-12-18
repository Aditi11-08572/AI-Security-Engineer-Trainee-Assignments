"""Fetch student marks, compute the average, and save a bar chart."""

import argparse
import sys
from pathlib import Path

from marks_report.api import API_URL, ScoresApiError, fetch_students
from marks_report.chart import save_bar_chart
from marks_report.display import format_students
from marks_report.stats import average_marks

DEFAULT_CHART = Path(__file__).resolve().parent.parent / "data" / "student_marks.png"


def build_parser():
    parser = argparse.ArgumentParser(
        description="Fetch student marks, compute the average, and plot a bar chart."
    )
    parser.add_argument(
        "--api-url",
        default=API_URL,
        help="URL of the JSON API returning student/marks records.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Maximum number of students to show (default: 5).",
    )
    parser.add_argument(
        "--chart",
        default=str(DEFAULT_CHART),
        help="Path for the saved bar chart image (default: data/student_marks.png).",
    )
    return parser


def run(api_url, limit, chart_path):
    students = fetch_students(api_url, limit=limit)
    if not students:
        print("No student records with usable marks were found.", file=sys.stderr)
        return 1

    average = average_marks(students)
    print(format_students(students, average))
    print()

    saved_path = save_bar_chart(students, chart_path, average=average)
    print(f"Bar chart saved to {saved_path}")
    return 0


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return run(args.api_url, args.limit, args.chart)
    except (ValueError, ScoresApiError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
