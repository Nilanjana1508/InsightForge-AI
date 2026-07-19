"""
Simple script to start the backend and run tests.
"""
import subprocess
import time
import sys
import os

print("Starting InsightForge AI Backend...")
print("=" * 60)

# Change to backend directory
os.chdir(os.path.dirname(__file__))

# Start the server
print("Launching uvicorn server...")
server_process = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app.main:app", "--reload", "--port", "8000"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

print(f"Server PID: {server_process.pid}")
print("Waiting for server to start...")
time.sleep(5)

# Check if server is running
try:
    import requests
    resp = requests.get("http://localhost:8000/health")
    if resp.status_code == 200:
        print("✓ Server is running successfully!")
        print("\nOpenAPI docs available at: http://localhost:8000/docs")
        print("Alternative docs: http://localhost:8000/redoc")
        print("\nPress Ctrl+C to stop the server.")
        
        # Keep running
        try:
            server_process.wait()
        except KeyboardInterrupt:
            print("\nShutting down...")
            server_process.terminate()
            server_process.wait(timeout=5)
    else:
        print(f"✗ Server returned status {resp.status_code}")
except Exception as e:
    print(f"✗ Could not connect to server: {e}")
    server_process.terminate()
