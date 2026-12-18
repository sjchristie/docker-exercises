from datetime import datetime, timezone
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
import time

START_TIME = time.monotonic()
SERVICE_NAME = os.getenv("SERVICE_NAME", "ops-heartbeat")
MESSAGE = os.getenv("STATUS_MESSAGE", "All systems nominal")
PORT = int(os.getenv("PORT", "8000"))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/health", "/status"):
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "not found"}).encode("utf-8"))
            return

        payload = {
            "service": SERVICE_NAME,
            "status": "ok",
            "message": MESSAGE,
            "uptime_seconds": round(time.monotonic() - START_TIME, 2),
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


def main():
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Starting {SERVICE_NAME} on port {PORT}...", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
