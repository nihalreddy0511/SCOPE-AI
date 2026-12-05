import subprocess
import sys
import time
import socket
import webview
from pathlib import Path

APP = Path(r"C:\Users\soumy\app.py")
PORT = 8501

server = subprocess.Popen([
    sys.executable, "-m", "streamlit", "run", str(APP),
    "--server.headless=true",
    f"--server.port={PORT}",
    "--browser.gatherUsageStats=false"
])

try:
    for _ in range(60):
        try:
            with socket.create_connection(("127.0.0.1", PORT), timeout=1):
                break
        except OSError:
            time.sleep(1)

    webview.create_window(
        "SCOPE AI | Smart Object Detection",
        f"http://127.0.0.1:{PORT}",
        width=1200,
        height=800,
        min_size=(900, 600)
    )
    webview.start()

finally:
    server.terminate()
    server.wait()