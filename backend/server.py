"""
RailbrainX — Backend Server Module
===================================
Lightweight Python HTTP server for serving the RailbrainX frontend.
Handles CORS, static file serving, and optional API proxy routes.
"""

import json
import http.server
import socketserver
from pathlib import Path
from urllib.parse import urlparse, parse_qs

FRONTEND_DIR = Path(__file__).parent.parent / "frontend"


class RailbrainXHandler(http.server.SimpleHTTPRequestHandler):
    """
    Custom HTTP request handler for RailbrainX.
    - Serves static frontend files
    - Adds CORS headers for API compatibility
    - Handles /api/health endpoint
    - Suppresses noisy default logs
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

    # ── CORS Headers ──────────────────────────────────────────
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-RapidAPI-Key")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    # ── API Routes ────────────────────────────────────────────
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/health":
            self._json_response({"status": "ok", "service": "RailbrainX", "version": "1.0.0"})
            return

        if parsed.path == "/api/config":
            self._json_response({
                "simulation": {
                    "total_trains": 18,
                    "total_stations": 12,
                    "frame_duration_ms": 200,
                    "conflict_detection": True,
                },
                "gps": {
                    "api_provider": "IRCTC RapidAPI",
                    "refresh_interval_sec": 180,
                    "live_trains_monitored": 5,
                }
            })
            return

        # Serve static files for all other routes
        super().do_GET()

    # ── Helpers ───────────────────────────────────────────────
    def _json_response(self, data: dict, status: int = 200):
        body = json.dumps(data, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass  # Suppress default server logs


class RailbrainXServer:
    """Wraps TCPServer for clean start/stop lifecycle."""

    def __init__(self, port: int = 5000):
        self.port = port
        self._httpd = None

    def start(self):
        socketserver.TCPServer.allow_reuse_address = True
        self._httpd = socketserver.TCPServer(("", self.port), RailbrainXHandler)
        self._httpd.serve_forever()

    def stop(self):
        if self._httpd:
            self._httpd.shutdown()
            self._httpd = None


if __name__ == "__main__":
    server = RailbrainXServer(port=5000)
    print(f"[RailbrainX] Server running on http://localhost:5000")
    try:
        server.start()
    except KeyboardInterrupt:
        server.stop()
