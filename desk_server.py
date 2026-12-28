"""Serve the Approval Desk as one web page on your own computer.

Run:  .\.venv\Scripts\python desk_server.py   then open http://127.0.0.1:8000
Uses only the Python standard library. It listens on 127.0.0.1, so only this computer can reach it.
"""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from assistant.desk import Desk

PAGE = Path(__file__).with_name("desk_page.html")
desk = Desk()
lock = threading.Lock()  # the desk is shared by every browser request


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, kind):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def send_cases(self):
        with lock:
            cases = [case.to_dict() for case in desk.cases.values()]
        self.send(200, json.dumps(cases), "application/json")

    def do_GET(self):
        if self.path == "/":
            self.send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/cases":
            self.send_cases()
        else:
            self.send(404, "Not found", "text/plain")

    def do_POST(self):
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            with lock:
                if self.path == "/api/submit":
                    desk.submit(str(body.get("message", "")), body.get("customer_id") or None)
                elif self.path == "/api/decide":
                    desk.decide(int(body["case_id"]), int(body["item_id"]), bool(body["approve"]))
                else:
                    return self.send(404, "Not found", "text/plain")
        except (ValueError, KeyError):
            return self.send(400, "Bad request", "text/plain")
        self.send_cases()

    def log_message(self, *args):
        pass  # keep the terminal quiet


if __name__ == "__main__":
    print("Approval Desk is running. Open http://127.0.0.1:8000  (press Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
