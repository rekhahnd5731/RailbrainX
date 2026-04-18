#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║           RailbrainX — AI Rail Traffic Management           ║
║                     Terminal Launcher v1.0                  ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys
import time
import socket
import threading
import webbrowser
import http.server
import socketserver
from pathlib import Path

# ── ANSI Colors ──────────────────────────────────────────────
RESET  = "\033[0m"
BOLD   = "\033[1m"
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
DIM    = "\033[2m"

# ── Configuration ─────────────────────────────────────────────
DEFAULT_PORT = 5000
FRONTEND_DIR = Path(__file__).parent / "frontend"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(f"""
{BLUE}{BOLD}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   {CYAN}██████╗  █████╗ ██╗██╗      ██████╗ ██████╗  █████╗ ██╗███╗   ██╗{BLUE}  ║
║   {CYAN}██╔══██╗██╔══██╗██║██║      ██╔══██╗██╔══██╗██╔══██╗██║████╗  ██║{BLUE}  ║
║   {CYAN}██████╔╝███████║██║██║█████╗██████╔╝██████╔╝███████║██║██╔██╗ ██║{BLUE}  ║
║   {CYAN}██╔══██╗██╔══██║██║██║╚════╝██╔══██╗██╔══██╗██╔══██║██║██║╚██╗██║{BLUE}  ║
║   {CYAN}██║  ██║██║  ██║██║███████╗ ██████╔╝██║  ██║██║  ██║██║██║ ╚████║{BLUE}  ║
║   {CYAN}╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝{BLUE}  ║
║                                                              ║
║         {GREEN}AI-Powered Rail Conflict Resolution System{BLUE}           ║
║                  {YELLOW}Built for Indian Railways{BLUE}                     ║
╚══════════════════════════════════════════════════════════════╝{RESET}
""")


def spinner(stop_event, message):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    i = 0
    while not stop_event.is_set():
        print(f"\r  {CYAN}{frames[i % len(frames)]}{RESET}  {message}", end="", flush=True)
        time.sleep(0.08)
        i += 1
    print(f"\r  {GREEN}✔{RESET}  {message}{' ' * 10}")


def find_free_port(start=DEFAULT_PORT):
    for port in range(start, start + 20):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("localhost", port)) != 0:
                return port
    return start


def boot_sequence():
    steps = [
        (0.4, "Initializing RailbrainX engine..."),
        (0.3, "Loading AI conflict resolver..."),
        (0.3, "Mounting rail network graph..."),
        (0.3, "Calibrating GPS tracking module..."),
        (0.2, "Preparing simulation environment..."),
        (0.2, "Starting local HTTP server..."),
    ]
    print(f"\n{BOLD}  System Boot Sequence{RESET}\n")
    for delay, msg in steps:
        stop = threading.Event()
        t = threading.Thread(target=spinner, args=(stop, msg), daemon=True)
        t.start()
        time.sleep(delay)
        stop.set()
        t.join()


class SilentHandler(http.server.SimpleHTTPRequestHandler):
    """Serve frontend files silently (no request logs)."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

    def log_message(self, fmt, *args):
        pass  # Suppress default server logs

    def log_request(self, *args):
        pass


def start_server(port):
    """Start the HTTP server in a daemon thread."""
    handler = SilentHandler
    httpd = socketserver.TCPServer(("", port), handler, bind_and_activate=False)
    httpd.allow_reuse_address = True
    httpd.server_bind()
    httpd.server_activate()
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def print_info(port):
    url = f"http://localhost:{port}"
    print(f"""
{BLUE}{'─' * 62}{RESET}
  {GREEN}{BOLD}✅  RailbrainX is running!{RESET}

  {WHITE}URL     {RESET}  {CYAN}{url}{RESET}
  {WHITE}Mode    {RESET}  Local HTTP Server (no internet needed)
  {WHITE}Version {RESET}  1.0.0  |  Python {sys.version.split()[0]}
  {WHITE}Frontend{RESET}  {FRONTEND_DIR}

  {YELLOW}Features Available:{RESET}
    {DIM}▸{RESET} Real-time Train Conflict Simulation
    {DIM}▸{RESET} AI-Powered Rerouting Engine
    {DIM}▸{RESET} Live GPS Tracking (IRCTC RapidAPI)
    {DIM}▸{RESET} Analytics Dashboard & Timetable
    {DIM}▸{RESET} Platform Management System
{BLUE}{'─' * 62}{RESET}
  {DIM}Press Ctrl+C to stop the server{RESET}
{BLUE}{'─' * 62}{RESET}
""")


def open_browser(url, delay=0.8):
    time.sleep(delay)
    webbrowser.open(url)


def check_frontend():
    index = FRONTEND_DIR / "index.html"
    if not index.exists():
        print(f"\n{RED}  ERROR: frontend/index.html not found!{RESET}")
        print(f"  Expected at: {index}")
        sys.exit(1)


def main():
    clear()
    banner()
    check_frontend()
    boot_sequence()

    port = find_free_port(DEFAULT_PORT)
    url  = f"http://localhost:{port}"

    try:
        httpd = start_server(port)
    except OSError as e:
        print(f"\n{RED}  ✖ Failed to start server: {e}{RESET}")
        sys.exit(1)

    print_info(port)

    # Open browser automatically
    threading.Thread(target=open_browser, args=(url,), daemon=True).start()

    # Keep running until Ctrl+C
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}  Shutting down RailbrainX...{RESET}")
        httpd.shutdown()
        print(f"{GREEN}  Goodbye! 🚂{RESET}\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
