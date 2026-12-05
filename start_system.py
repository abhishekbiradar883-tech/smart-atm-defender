"""
All-in-One Launcher for IoT Smart ATM Crime Detection & Prevention System.
Initializes Database, AI Vision Camera, Flask Server, and opens the Dashboard in your default browser.
"""

import os
import sys
import time
import webbrowser
import threading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from database import db
from backend import config
from backend.app import app
from ai_vision.mask_detector import detector


def open_browser():
    """Opens dashboard URL after brief server spinup delay."""
    time.sleep(1.5)
    url = f"http://127.0.0.1:{config.SERVER_PORT}"
    print(f"\n[Launcher] Launching Smart ATM Security Dashboard in browser: {url}")
    webbrowser.open(url)


def main():
    print("=" * 70)
    print("   IoT SMART ATM CRIME DETECTION & PREVENTION SYSTEM (ESP32 + AI)   ")
    print("=" * 70)
    print(f"[*] Base Directory: {BASE_DIR}")
    
    # 1. Initialize SQLite Database
    print("[*] Initializing SQLite Security Database...")
    db.init_db()

    # 2. Start AI Camera Stream
    print("[*] Initializing AI Mask Detection Video Engine...")
    detector.start_camera()

    # 3. Schedule Browser Open
    threading.Thread(target=open_browser, daemon=True).start()

    # 4. Start Flask Server
    print(f"[*] Starting Security Server on http://{config.SERVER_HOST}:{config.SERVER_PORT}")
    print("=" * 70)
    print("Press CTRL+C at any time to gracefully stop the system.\n")
    
    try:
        app.run(host=config.SERVER_HOST, port=config.SERVER_PORT, debug=False, threaded=True)
    except KeyboardInterrupt:
        print("\n[Launcher] Stopping camera and shutting down server...")
        detector.stop_camera()
        print("[Launcher] System safely stopped.")


if __name__ == "__main__":
    main()
