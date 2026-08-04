"""
File: run_project.py

Purpose:
Start the complete Farmer Schemes RAG application.
"""

import os
import sys
import time
import subprocess
import requests
import webbrowser


# --------------------------------------------------
# Helper Function
# --------------------------------------------------

def wait_for_service(url, timeout=60):
    """Wait until a service is available."""

    print(f"Waiting for {url} ...")

    start = time.time()

    while time.time() - start < timeout:

        try:
            requests.get(url)

            print(f"✓ {url} is Ready")

            return True

        except requests.exceptions.ConnectionError:

            time.sleep(1)

    return False


# --------------------------------------------------
# Project Paths
# --------------------------------------------------

project_root = os.path.dirname(os.path.abspath(__file__))

backend_path = os.path.join(project_root, "backend")

frontend_path = os.path.join(project_root, "frontend")

python = sys.executable


print("=" * 60)
print("🌾 Farmer Schemes RAG Bot")
print("=" * 60)

print(f"\nPython : {python}")

# --------------------------------------------------
# Start FastAPI
# --------------------------------------------------

print("\n🚀 Starting FastAPI...")

backend_process = subprocess.Popen(
    [
        python,
        "-m",
        "uvicorn",
        "app.main:app",
        "--reload"
    ],
    cwd=backend_path
)

if not wait_for_service("http://127.0.0.1:8000"):
    print("❌ FastAPI failed to start.")
    backend_process.terminate()
    sys.exit(1)

# --------------------------------------------------
# Start Streamlit
# --------------------------------------------------

print("\n🚀 Starting Streamlit...")

frontend_process = subprocess.Popen(
    [
        python,
        "-m",
        "streamlit",
        "run",
        "app.py",
        "--server.headless",
        "true"
    ],
    cwd=frontend_path
)

if not wait_for_service("http://127.0.0.1:8501"):
    print("❌ Streamlit failed to start.")

    backend_process.terminate()
    frontend_process.terminate()

    sys.exit(1)

# --------------------------------------------------
# Open Browser
# --------------------------------------------------

print("\n🌐 Opening Browser...")

webbrowser.open("http://localhost:8501")

print("\n✅ Application Started Successfully!")

print("=" * 60)

print("\nPress CTRL + C to stop the application.\n")

# --------------------------------------------------
# Keep Application Running
# --------------------------------------------------

try:

    while True:
        time.sleep(1)

except KeyboardInterrupt:

    print("\nStopping Application...")

    backend_process.terminate()

    frontend_process.terminate()

    print("Application Closed Successfully!")