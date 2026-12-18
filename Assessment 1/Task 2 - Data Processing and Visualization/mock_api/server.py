"""Tiny mock API that serves student marks as JSON over HTTP.

Run from the task2 folder:

    python -m mock_api.server

Then the app can fetch http://localhost:8000/students
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "students.json"
HOST = "localhost"
PORT = 8000


class MarksHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.rstrip("/") not in ("", "/students"):
            self.send_error(404, "Not found")
            return
        payload = DATA_FILE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")


def main():
    server = HTTPServer((HOST, PORT), MarksHandler)
    print(f"Mock marks API listening on http://{HOST}:{PORT}/students")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
