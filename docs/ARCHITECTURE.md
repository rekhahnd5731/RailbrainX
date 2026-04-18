# RailbrainX — System Architecture

## Overview

RailbrainX is a **single-page application (SPA)** served by a lightweight Python HTTP server. All simulation logic runs entirely in the browser using vanilla JavaScript and HTML5 Canvas — no backend computation is required for the core features.

---

## Component Diagram

```
User Terminal
     │
     ▼
 python run.py
     │
     ├── Boot sequence (animated terminal output)
     ├── Finds free port (default: 5000)
     ├── Starts backend/server.py in background thread
     └── Opens browser → http://localhost:PORT
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Python HTTP Server  │
                    │  (socketserver)      │
                    │                      │
                    │  GET /              → frontend/index.html
                    │  GET /api/health   → JSON
                    │  GET /api/config   → JSON
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Browser (Client)   │
                    │                      │
                    │  ┌───────────────┐   │
                    │  │  Simulation   │   │
                    │  │  Engine (JS)  │   │
                    │  └───────┬───────┘   │
                    │          │           │
                    │  ┌───────▼───────┐   │
                    │  │ Canvas Render │   │
                    │  │ (HTML5 2D API)│   │
                    │  └───────────────┘   │
                    │                      │
                    │  ┌───────────────┐   │
                    │  │  GPS Module   │───┼──→ IRCTC RapidAPI
                    │  │  (fetch API)  │   │    (optional, live data)
                    │  └───────────────┘   │
                    └─────────────────────┘
```

---

## Module Breakdown

### `run.py` — Entry Point
- Renders animated ASCII banner and boot sequence in terminal
- Detects a free TCP port (starts at 5000)
- Instantiates `SilentHandler` (extends `SimpleHTTPRequestHandler`)
- Starts server in a daemon thread (exits when main thread exits)
- Opens the default browser after 0.8s delay

### `backend/server.py` — HTTP Server
- Extends Python's built-in `http.server.SimpleHTTPRequestHandler`
- Adds CORS headers to all responses (required for API calls from browser)
- Handles `/api/health` and `/api/config` routes
- All other routes fall through to static file serving from `frontend/`

### `backend/config.py` — Configuration
- Single source of truth for all configurable values
- Reads from environment variables where applicable
- Imported by `server.py` and `run.py`

### `frontend/index.html` — Full Application
Self-contained single-file application containing:

| Section | Lines | Purpose |
|---------|-------|---------|
| CSS Variables | ~1–50 | Design tokens (colors, fonts, spacing) |
| Layout CSS | ~50–300 | Full responsive grid layout |
| Component CSS | ~300–600 | Cards, modals, badges, charts |
| HTML Structure | ~600–900 | DOM scaffold for all 5 pages |
| Train Data | ~900–1100 | Static train/route/station data |
| Simulation Engine | ~1100–1500 | Frame generation, conflict detection |
| Canvas Renderer | ~1500–1900 | Map drawing, train animation |
| GPS Module | ~1900–2200 | India map, live API, station tooltips |
| Analytics | ~2200–2450 | Chart.js charts, KPI updates |
| Navigation | ~2450–2665 | Tab switching, keyboard shortcuts |

---

## Data Flow

### Simulation Loop
```
generateFrames()
     │
     ▼ (pre-computes 300 frames at startup)
frames[]  ←  array of train positions + conflict states
     │
     ▼ (requestAnimationFrame loop)
updateFrame(frameIdx)
     │
     ├── draw(frame)          → Canvas rendering
     ├── updateKPIs(frame)    → KPI bar values
     ├── renderAlerts(frame)  → Right panel alerts
     └── detectConflict(frame)→ Modal trigger
```

### Conflict Resolution
```
detectConflict()
     │ (two trains same segment, opposite direction OR same platform)
     ▼
showConflictModal(trainA, trainB)
     │
     ├── [AI Resolve] → computeReroute() → showRerouteAlert()
     ├── [Manual]     → priorityModal()
     └── [Skip]       → dismissModal()
```

### GPS Module
```
gpsStartLoop()
     │
     ├── initGPSCanvas()   → pan/zoom/tooltip listeners
     ├── gpsDrawFrame()    → requestAnimationFrame loop
     │     ├── drawIndiaBackground()
     │     ├── drawRoutes()
     │     └── drawTrainMarkers()
     └── gpsRefresh()      → fetch IRCTC RapidAPI (if key present)
```

---

## Why Single-File Frontend?

The entire frontend is `frontend/index.html` (one file) because:
1. **Portability** — can be opened directly in a browser (double-click) for quick testing
2. **Zero build step** — no webpack, vite, or npm required
3. **GitHub Pages compatible** — deploy by pointing GH Pages to `frontend/` folder

---

## Future Extensibility

To add a real backend (e.g., FastAPI):
1. Replace `backend/server.py` with FastAPI app
2. Add `uvicorn` to `requirements.txt`
3. Serve `frontend/` as static files via FastAPI's `StaticFiles`
4. Connect GPS WebSocket for push-based live updates
