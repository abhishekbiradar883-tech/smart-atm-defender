# IoT-Based Smart ATM Crime Detection & Prevention System

An end-to-end IoT security solution combining **ESP32 microcontroller hardware**, **AI Computer Vision (OpenCV Face & Mask Detection)**, **Inductive Metal & Weapon Sensing**, **Servo-actuated Security Door Locking**, **Warning & Emergency Buzzer Siren**, and a **Real-Time Web Security Operations Center (SOC) Dashboard**.

---

## 🎯 Key Capabilities & Workflow

```mermaid
flowchart TD
    A[ATM Cabin Vacant - Status: NORMAL] -->|IR Sensor Detects Person| B[Person Detected - Status: MONITORING]
    B --> C{AI Camera Checks Mask}
    C -->|No Mask Detected| D[Status: ACCESS ALLOWED - Normal ATM Usage]
    C -->|Mask Detected| E[Status: WARNING - PLEASE REMOVE MASK]
    E --> F[Warning Buzzer Beeps & 10s Countdown Starts]
    F --> G{Mask Removed within 10s?}
    G -->|YES| H[Mask Removed - ACCESS ALLOWED - Buzzer Off]
    G -->|NO - 10s Timeout| I[Status: CRIME ALERT - Alarm Siren Sounded]
    
    A & B & C & D & E & F & G & H & I -->|At Any Time: Metal Detector Triggers| J[Status: SECURITY ALERT - DANGEROUS METAL DETECTED]
    J --> K[Servo Closes ATM Door to 90° - Lock Cabin]
    J --> L[Continuous Emergency Alarm Siren]
    J --> M[Incident Recorded with Timestamp in Database]
    
    I & J --> N[Operator Issues System Reset via Dashboard]
    N --> A
```

---

## 📂 Project Structure

```
crime/
├── esp32_firmware/
│   └── esp32_atm_security.ino      # ESP32 Arduino sketch with safe GPIO config, REST sync & state machine
├── ai_vision/
│   ├── mask_detector.py            # Real-time AI Face & Mask detection with confidence scoring & MJPEG streamer
│   ├── face_detector.py            # Universal multi-backend face locator (Cascade / DNN / Geometry)
│   └── test_camera.py              # Standalone camera & AI model verification tool
├── backend/
│   ├── app.py                      # Flask REST API server, state machine coordinator & video feed
│   ├── state_manager.py            # Central security state engine & 10s countdown timer
│   └── config.py                   # Port, host, timing constants, and system configurations
├── database/
│   ├── db.py                       # SQLite database manager for event logging & log exports
│   └── schema.sql                  # Database table definitions
├── frontend/
│   ├── templates/
│   │   └── index.html              # Modern Dark Security Operations Center (SOC) Dashboard
│   └── static/
│       ├── css/
│       │   └── style.css           # High-tech dark cybersecurity styling & responsive layout
│       └── js/
│           └── dashboard.js        # Real-time state polling, Web Audio sirens, countdown widget, controls
├── docs/
│   ├── hardware_connections.md     # Detailed wiring table, ESP32 pinout selection guide & circuit schematics
│   ├── bill_of_materials.md        # Complete Bill of Materials with component specs and alternatives
│   └── api_documentation.md        # REST API endpoint reference
├── tests/
│   └── test_system.py              # Automated unit tests for DB, state machine, AI, and API
├── requirements.txt                # Python dependencies
├── start_system.py                 # All-in-one launcher (Backend + AI Vision + Web Browser)
├── start_system.bat                # Windows 1-click batch launcher
└── README.md                       # Master Documentation
```

---

## 🔌 Hardware Connection Guide (ESP32)

| Component | Pin / Signal | ESP32 GPIO | Description / Safety Notes |
|---|---|---|---|
| **IR Obstacle Sensor** | `OUT` | **GPIO 13** | Detects person entering ATM room (Active LOW) |
| | `VCC` | 3.3V / 5V | Sensor power |
| | `GND` | GND | Common Ground |
| **Metal Detector Sensor** | `OUT` | **GPIO 14** | Detects knives, weapons, hammers, crowbars |
| | `VCC` | 5V / 3.3V | Sensor power |
| | `GND` | GND | Common Ground |
| **Servo Motor (SG90 / MG996R)** | `PWM / Signal` | **GPIO 18** | Prototype ATM Door: 0° = Open, 90° = Closed/Locked |
| | `VCC (+)` | VIN (5V) / Ext 5V | Motor power |
| | `GND (-)` | GND | Common Ground |
| **Active Buzzer** | `Positive (+)` | **GPIO 19** | Alarm siren & warning beeps |
| | `Negative (-)` | GND | Common Ground |
| **Status LED Red** | `Anode (+)` | **GPIO 21** | Security / Crime Alert (via 220Ω resistor) |
| **Status LED Yellow** | `Anode (+)` | **GPIO 22** | Mask Warning Countdown (via 220Ω resistor) |
| **Status LED Green** | `Anode (+)` | **GPIO 23** | System Normal / Access Allowed (via 220Ω resistor) |
| **Webcam** | `USB` | **PC USB Port** | Processed by AI Vision module |

> [!NOTE]
> All selected GPIOs on the ESP32 (GPIO 13, 14, 18, 19, 21, 22, 23) strictly avoid strapping pins (GPIO 0, 2, 6–11, 12, 15) to guarantee 100% reliable booting and flashing.

---

## 🚀 Quick Start Guide

### 1. Software Setup (PC / Server)
Install dependencies (Python 3.8+ required):
```bash
pip install -r requirements.txt
```

### 2. Launch the System
On Windows, double-click:
```bash
start_system.bat
```
Or run directly from terminal:
```bash
python start_system.py
```
This will:
- Initialize the SQLite database (`database/atm_security.db`).
- Start the AI Vision Mask Detection Camera engine.
- Launch the Flask REST API server on `http://localhost:5000`.
- Automatically open the **Security Operations Center Dashboard** in your default web browser.

---

## 💻 ESP32 Firmware Flashing (Arduino IDE)

1. Open `esp32_firmware/esp32_atm_security.ino` in Arduino IDE.
2. In **Library Manager** (`Ctrl+Shift+I`), install:
   - `ESP32Servo` by Kevin Harrington
   - `ArduinoJson` by Benoit Blanchon (version 6.x or 7.x)
3. In `esp32_atm_security.ino`, update your Wi-Fi credentials and PC Server IP:
   ```cpp
   const char* WIFI_SSID          = "YOUR_WIFI_SSID";
   const char* WIFI_PASSWORD      = "YOUR_WIFI_PASSWORD";
   const char* SERVER_TELEMETRY_URL = "http://192.168.1.100:5000/api/esp32/telemetry";
   ```
4. Select **Tools > Board > ESP32 Dev Module**, select your COM port, and click **Upload**.

---

## 🧪 Testing the Complete System

The system can be fully demonstrated either with **Physical ESP32 Hardware** or with the **Built-in Virtual Hardware Test Bench** in the web dashboard:

1. **Normal Entry & Mask Verification**:
   - Trigger the IR Sensor (or click **Simulate Person Entry (IR)** in the dashboard).
   - System displays `PERSON DETECTED / ENTRY DETECTED` and enters `MONITORING` mode.
   - If wearing a mask (or click **Toggle Mask Detection (AI)**), system displays `PLEASE REMOVE MASK` with confidence percentage (e.g. `96.5%`), activates the warning buzzer, and starts the **10-Second Countdown**.
   - If mask is removed before timeout, status returns to `NORMAL` with `MASK REMOVED - ACCESS ALLOWED`.
   - If mask is not removed after 10 seconds, system triggers `CRIME ALERT - MASK NOT REMOVED` and sounds the emergency alarm siren.

2. **Dangerous Metal / Weapon Detection**:
   - Place a metal object near the metal detector (or click **Simulate Dangerous Metal Detected** in the dashboard).
   - System immediately switches to `SECURITY ALERT`, displays `DANGEROUS METAL DETECTED`, actuates the servo motor to **close and lock the prototype door (90°)**, sounds the continuous alarm siren, and logs the incident with exact timestamp in the database.

3. **Administrator Controls**:
   - Click **Reset Security System** to restore the ATM to normal idle state, unlock the door (0°), and silence alarms.
   - Use **Open Door / Close Door** for prototype testing.
   - Click **Export CSV** to download the complete event history.

---

## 🔬 Running Automated Tests

Run the built-in unit test suite to verify database queries, state machine transitions, and API endpoints:
```bash
python -m unittest tests/test_system.py
```
