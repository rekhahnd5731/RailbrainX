"""
RailbrainX — Configuration Module
====================================
Central configuration for the RailbrainX server and simulation.
All environment-specific settings should be modified here.
"""

import os

# ── Server ─────────────────────────────────────────────────────────────────
SERVER_HOST = os.getenv("RAILBRAINX_HOST", "localhost")
SERVER_PORT  = int(os.getenv("RAILBRAINX_PORT", "5000"))
DEBUG        = os.getenv("RAILBRAINX_DEBUG", "false").lower() == "true"

# ── External APIs ──────────────────────────────────────────────────────────
# Get your free key at: https://rapidapi.com/navdeep1541995/api/irctc1
RAPIDAPI_KEY  = os.getenv("RAPIDAPI_KEY", "")
RAPIDAPI_HOST = "irctc1.p.rapidapi.com"

# ── Simulation Defaults ────────────────────────────────────────────────────
SIM_TOTAL_FRAMES    = 300      # Total simulation time steps
SIM_FRAME_MS        = 200      # Milliseconds per frame (playback speed)
SIM_TOTAL_TRAINS    = 18       # Number of trains in simulation
SIM_TOTAL_STATIONS  = 12      # Railway stations modelled
SIM_AUTO_CONFLICT   = True     # Auto-generate conflicts for demo

# ── GPS Tracking ───────────────────────────────────────────────────────────
GPS_REFRESH_SEC     = 180      # Seconds between live API refresh
GPS_MAX_LIVE_TRAINS = 5        # Max trains to track via live API

# ── AI Rerouting ───────────────────────────────────────────────────────────
AI_REROUTE_CONFIDENCE_THRESHOLD = 0.75   # Min confidence to auto-apply reroute
AI_DELAY_SAVE_TARGET_MIN        = 15     # Target delay reduction in minutes

# ── Paths ──────────────────────────────────────────────────────────────────
from pathlib import Path
BASE_DIR     = Path(__file__).parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
ASSETS_DIR   = BASE_DIR / "assets"
DOCS_DIR     = BASE_DIR / "docs"
