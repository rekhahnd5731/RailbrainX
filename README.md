# 🚂 RailbrainX — AI Rail Conflict Resolution System

<div align="center">

![RailbrainX Banner](assets/screenshots/banner.png)

**An AI-powered real-time railway traffic management and conflict resolution platform**  
*Built for Indian Railways · Live GPS Tracking · Intelligent Rerouting*

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)]()
[![No Dependencies](https://img.shields.io/badge/Dependencies-Zero-orange)]()

</div>

---

## 📌 What is RailbrainX?

**RailbrainX** is a full-featured railway traffic simulation and conflict resolution dashboard built with pure HTML5 Canvas, JavaScript, and Python. It models **18 trains across 12 stations** on the Indian rail network, detects **head-on and crossing conflicts in real time**, and uses an **AI engine to automatically reroute trains** — saving minutes of delay per incident.

> Think of it as an air traffic control system — but for trains. 🚆

---

## ✨ Features

### 🗺️ Real-Time Simulation
- Live animated railway map with 18 trains across 12 stations
- Zoom, pan, and inspect individual trains on the canvas
- Frame-by-frame playback with speed control (1× to 8×)
- Visual conflict highlighting with pulsing red alerts

### 🤖 AI Conflict Resolver
- Detects **head-on**, **crossing**, and **platform** conflicts automatically
- AI engine proposes optimal reroutes with confidence scores
- Shows **delay impact analysis**: current delay → projected → rerouted → time saved
- One-click accept or manual override

### 📡 Live GPS Tracking
- Integrates with **IRCTC RapidAPI** for real train position data
- Canvas-based map of India with animated train markers
- Live vs. scheduled mode toggle
- Station tooltips with type (Major Terminal / Junction / Station)

### 📊 Analytics Dashboard
- Real-time KPI bar: On-Time %, Conflicts, Delay Minutes, AI Score
- Charts: delay trends, throughput, conflict history, on-time performance
- Route performance matrix across all train types

### 🚉 Platform Management
- Assign trains to platforms manually or via AI
- Hold / Release train controls
- Platform occupancy visualizer with terminal log

### 📋 Timetable View
- Full schedule for all 18 trains
- Filter by train type: Vande Bharat, Shatabdi, Express, Mail, Passenger, Freight
- Search by train number or name

---

## 🖼️ Screenshots

> *Coming soon — run the app and take screenshots to add here!*

| Dashboard | GPS Tracking | Analytics |
|-----------|-------------|-----------|
| ![Dashboard](assets/screenshots/dashboard.png) | ![GPS](assets/screenshots/gps.png) | ![Analytics](assets/screenshots/analytics.png) |

---

## 🗂️ Project Structure

```
RailbrainX/
│
├── run.py                   ← 🚀 START HERE — Terminal launcher
│
├── frontend/
│   └── index.html           ← Full app (HTML + CSS + JS, single file)
│
├── backend/
│   ├── __init__.py          ← Package init
│   ├── server.py            ← HTTP server with CORS + API routes
│   └── config.py            ← All configuration settings
│
├── assets/
│   └── screenshots/         ← App screenshots for README
│
├── docs/
│   ├── ARCHITECTURE.md      ← System design details
│   └── API.md               ← API reference (RapidAPI setup)
│
├── requirements.txt         ← Zero external dependencies!
├── .gitignore
└── README.md
```

---

## ⚡ Quick Start

### Prerequisites
- **Python 3.7+** (standard library only — no pip install needed!)
- A modern browser (Chrome, Firefox, Edge)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/RailbrainX.git
cd RailbrainX
```

### 2. Launch the App

```bash
python run.py
```

That's it! The terminal will show a boot sequence and automatically open the app in your browser.

```
╔══════════════════════════════════════════════════════════════╗
║           RailbrainX — AI Rail Traffic Management           ║
╚══════════════════════════════════════════════════════════════╝

  System Boot Sequence

  ✔  Initializing RailbrainX engine...
  ✔  Loading AI conflict resolver...
  ✔  Mounting rail network graph...
  ✔  Calibrating GPS tracking module...
  ✔  Preparing simulation environment...
  ✔  Starting local HTTP server...

──────────────────────────────────────────────────────────────
  ✅  RailbrainX is running!

  URL       http://localhost:5000
  Mode      Local HTTP Server (no internet needed)
```

### 3. Stop the Server

Press `Ctrl+C` in the terminal.

---

## 🎮 How to Use

### Running the Simulation

| Action | How |
|--------|-----|
| **Start simulation** | Click `▶ Play` button |
| **Pause / Resume** | Click `⏸ Pause` or press `Space` |
| **Step forward/back** | Arrow keys `← →` |
| **Reset** | Click `↺ Reset` or press `R` |
| **Zoom in/out** | `+` / `-` keys or mouse scroll |
| **Pan the map** | Click and drag |

### When a Conflict is Detected
1. A **red modal** appears showing the conflicting trains
2. Choose:
   - **🤖 AI Resolve** — Let the AI calculate the best reroute
   - **✋ Manual** — Override train priority yourself
   - **⏭ Skip** — Dismiss and continue
3. The AI reroute panel shows: original route vs. alternate route, delay saved, and confidence score

### Enabling Live GPS (Optional)
1. Get a free API key from [RapidAPI IRCTC](https://rapidapi.com/navdeep1541995/api/irctc1)
2. Click the **API key banner** at the top and paste your key
3. Navigate to the **Live GPS** tab
4. Click **🔄 Sync API** to fetch real-time train positions

---

## ⚙️ Configuration

Edit `backend/config.py` to customize:

```python
SERVER_PORT  = 5000          # Change the server port
SIM_TOTAL_TRAINS = 18        # Number of trains to simulate
SIM_FRAME_MS = 200           # Simulation speed (lower = faster)
GPS_REFRESH_SEC = 180        # Live GPS refresh interval (seconds)

# Optional: Set your RapidAPI key as environment variable
# export RAPIDAPI_KEY=your_key_here
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│                  run.py                     │
│         Terminal Boot + Auto Browser        │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│           backend/server.py                 │
│     Python HTTP Server (stdlib only)        │
│     Routes: /  →  frontend/index.html       │
│             /api/health  →  JSON            │
│             /api/config  →  JSON            │
└──────────────────┬──────────────────────────┘
                   │ serves
                   ▼
┌─────────────────────────────────────────────┐
│          frontend/index.html                │
│                                             │
│  ┌──────────┐  ┌────────────┐  ┌─────────┐  │
│  │ HTML5    │  │ JavaScript │  │ CSS3    │  │
│  │ Canvas   │  │ Simulation │  │ Dark UI │  │
│  │ (Map)    │  │ Engine     │  │         │  │
│  └──────────┘  └────────────┘  └─────────┘  │
│                                             │
│  External: Chart.js (CDN) · Google Fonts    │
│  Optional: IRCTC RapidAPI (live GPS)        │
└─────────────────────────────────────────────┘
```

---

## 🚆 Train Roster

| # | Train Name | Type | Route |
|---|------------|------|-------|
| 12301 | Howrah Rajdhani | Rajdhani | HWH → NDLS |
| 12951 | Mumbai Rajdhani | Rajdhani | BCT → NDLS |
| 12002 | Bhopal Shatabdi | Shatabdi | BPL → NDLS |
| 22439 | Vande Bharat | VandeBharat | NDLS → ASR |
| 12303 | Poorva Express | Express | HWH → NDLS |
| 12723 | Telangana Express | Express | HYB → NDLS |
| … and 12 more | | | |

---

## 📡 API Reference

### Built-in Endpoints (served by `backend/server.py`)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serves the main application |
| `/api/health` | GET | Server health check |
| `/api/config` | GET | Returns simulation configuration |

### External API (Optional)

**IRCTC Live Train Status** via RapidAPI:
- Provider: `irctc1.p.rapidapi.com`
- Used for: Real-time train delay, current station, speed
- Free tier: 100 requests/month
- [Get API Key →](https://rapidapi.com/navdeep1541995/api/irctc1)

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3, JavaScript (ES6+) |
| Canvas Rendering | HTML5 Canvas API |
| Charts | Chart.js 4.4.1 |
| Fonts | Inter, JetBrains Mono (Google Fonts) |
| Backend | Python 3 (stdlib only) |
| Live Data | IRCTC RapidAPI |
| Packaging | Zero dependencies |

---

## 🤝 Contributing

Contributions are welcome! Ideas for improvement:

- [ ] Add more train routes (South India, Northeast)  
- [ ] Integrate OpenStreetMap for satellite background  
- [ ] Export simulation reports as PDF  
- [ ] WebSocket support for multi-user collaboration  
- [ ] FastAPI backend for advanced routing logic  

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

## 👨‍💻 Author

Built with ❤️ for Indian Railways and railway safety research.

---

<div align="center">

**[⭐ Star this repo](https://github.com/YOUR_USERNAME/RailbrainX)** if you found it useful!

</div>
