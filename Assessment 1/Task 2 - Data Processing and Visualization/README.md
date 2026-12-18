# Assignment 2: Data Processing and Visualization

A small Python program that fetches student test scores from a JSON API over HTTP, calculates the average marks, and saves a bar chart.

## Data source

The project includes a tiny mock API (`mock_api/`) that serves student marks over HTTP. Its records live in `mock_api/students.json`:

```json
[
    {"student": "A", "marks": 80},
    {"student": "B", "marks": 70},
    {"student": "C", "marks": 90},
    {"student": "D", "marks": 60}
]
```

Any other endpoint returning a JSON list of `{"student": ..., "marks": ...}` records works too — the URL is configurable via `--api-url` or the `API_URL` constant in `marks_report/api.py`.

## Folder structure

```
task2/
├── marks_report/
│   ├── __init__.py
│   ├── api.py          # HTTP request and JSON parsing (student/marks fields)
│   ├── stats.py        # Average marks calculation
│   ├── chart.py        # Bar chart rendering with matplotlib
│   ├── display.py      # Console formatting
│   └── main.py         # Command-line entry point
├── mock_api/
│   ├── __init__.py
│   ├── server.py       # Mock JSON API (stdlib http.server)
│   └── students.json   # The student/marks records it serves
├── data/
│   └── student_marks.png  # Created on each run
├── requirements.txt
└── README.md
```

## Setup

From this folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

Terminal 1 — start the mock API:

```powershell
python -m mock_api.server
```

Terminal 2 — run the program:

```powershell
python -m marks_report.main
```

That fetches up to 5 students, prints their marks and the average, and saves `data/student_marks.png`.

```powershell
python -m marks_report.main --limit 4 --chart data\chart.png
python -m marks_report.main --api-url "https://example.com/students"  # any compatible endpoint
```

## What the program does

1. `api.py` sends a GET request with `requests` and reads the `student` and `marks` fields from each record. Records without a usable name or a non-numeric marks value are skipped.
2. `stats.py` computes the mean of all displayed students' marks: `(80 + 70 + 90 + 60) / 4 = 75`.
3. `chart.py` draws a bar chart with one bar per student, the score on top of each bar, and a dashed red line at the average.
4. `display.py` prints a table of student names and marks followed by the average.

Network failures, non-JSON responses, and missing data are reported on stderr and the program exits with status 1.
