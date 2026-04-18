# RailbrainX — API Reference

## Built-in API Endpoints

The Python backend exposes these endpoints when `run.py` is running:

### `GET /api/health`
Returns server health status.

**Response:**
```json
{
  "status": "ok",
  "service": "RailbrainX",
  "version": "1.0.0"
}
```

---

### `GET /api/config`
Returns the current simulation configuration.

**Response:**
```json
{
  "simulation": {
    "total_trains": 18,
    "total_stations": 12,
    "frame_duration_ms": 200,
    "conflict_detection": true
  },
  "gps": {
    "api_provider": "IRCTC RapidAPI",
    "refresh_interval_sec": 180,
    "live_trains_monitored": 5
  }
}
```

---

## External API — IRCTC Live Train Status

RailbrainX optionally integrates with the **IRCTC RapidAPI** for real-time train position data.

### Setup

1. Sign up at [https://rapidapi.com](https://rapidapi.com)
2. Subscribe to: **IRCTC API** by navdeep1541995
   - URL: `https://rapidapi.com/navdeep1541995/api/irctc1`
   - Free tier: **100 requests/month**
3. Copy your `X-RapidAPI-Key`
4. In the app: click the **blue API banner** at the top and paste your key

Your key is stored in browser `localStorage` — it's never sent to the RailbrainX server.

---

### Endpoint Used

```
GET https://irctc1.p.rapidapi.com/api/v1/liveTrainStatus
```

**Query Parameters:**

| Parameter | Example | Description |
|-----------|---------|-------------|
| `trainNo` | `12951` | Train number |
| `startingStationCode` | `NDLS` | Origin station code |
| `endingStationCode` | `BCT` | Destination station code |
| `departureDate` | `19-04-2026` | Date in DD-MM-YYYY |
| `locale` | `en` | Language |

**Headers:**

```
X-RapidAPI-Key: YOUR_KEY_HERE
X-RapidAPI-Host: irctc1.p.rapidapi.com
```

**Sample Response:**
```json
{
  "data": {
    "train_number": "12951",
    "train_name": "MUMBAI RAJDHANI",
    "current_station_code": "RTM",
    "delay": 12,
    "speed": 110
  }
}
```

**Fields Used by RailbrainX:**

| Field | Used For |
|-------|----------|
| `delay` | Delay badge on GPS map marker |
| `current_station_code` | Position on India map |
| `speed` | Display in train sidebar |

---

## Station Codes Reference

| Code | Station | State | Type |
|------|---------|-------|------|
| NDLS | New Delhi | Delhi | Major Terminal |
| HWH | Howrah | West Bengal | Major Terminal |
| BCT | Mumbai CST | Maharashtra | Major Terminal |
| MAS | Chennai Central | Tamil Nadu | Major Terminal |
| SBC | Bengaluru City | Karnataka | Major Terminal |
| HYB | Hyderabad Deccan | Telangana | Major Terminal |
| ASR | Amritsar | Punjab | Major Terminal |
| JP | Jaipur | Rajasthan | Junction |
| BPL | Bhopal | Madhya Pradesh | Junction |
| NGP | Nagpur | Maharashtra | Junction |
| BSB | Varanasi | Uttar Pradesh | Junction |
| PNBE | Patna | Bihar | Junction |
