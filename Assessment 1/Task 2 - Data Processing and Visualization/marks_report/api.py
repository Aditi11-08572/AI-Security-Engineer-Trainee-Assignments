"""Fetch and normalize student marks from a JSON API."""

import requests

# Default endpoint: the mock API included in this project
# (python -m mock_api.server). Override with --api-url or edit this constant.
API_URL = "http://localhost:8000/students"
REQUEST_TIMEOUT_SECONDS = 15


class ScoresApiError(Exception):
    """Raised when the marks API cannot return usable data."""


def fetch_students(api_url, limit=5):
    """Return up to *limit* students with their marks.

    Each student is a dict with name and marks. Records that have no
    usable student name or a non-numeric marks value are skipped.
    """
    if not api_url:
        raise ScoresApiError("No API URL configured. Pass --api-url.")
    if limit < 1:
        raise ValueError("Limit must be at least 1.")

    try:
        response = requests.get(api_url, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
    except requests.Timeout as exc:
        raise ScoresApiError("The marks API timed out. Try again in a moment.") from exc
    except requests.RequestException as exc:
        raise ScoresApiError(f"Could not reach the marks API: {exc}") from exc

    try:
        payload = response.json()
    except ValueError as exc:
        raise ScoresApiError("The marks API returned a response that is not JSON.") from exc

    if not isinstance(payload, list):
        raise ScoresApiError("The marks API response did not include a list of students.")

    students = []
    for record in payload:
        student = normalize_student(record)
        if student is not None:
            students.append(student)
        if len(students) >= limit:
            break
    return students


def normalize_student(record):
    """Turn one API record into {name, marks}, or None if unusable."""
    if not isinstance(record, dict):
        return None

    student = record.get("student")
    if not isinstance(student, str) or not student.strip():
        return None

    marks = record.get("marks")
    if isinstance(marks, bool) or not isinstance(marks, (int, float)):
        return None

    return {"name": student.strip(), "marks": marks}
