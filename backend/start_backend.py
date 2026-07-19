"""
Start backend server and keep it running for testing.
"""
import subprocess
import sys
import time
import os

os.chdir(os.path.dirname(__file__))

print("=" * 70)
print("STARTING BACKEND SERVER")
print("=" * 70)
print()

# First, seed the database
print("Step 1: Initializing database with test data...")
result = subprocess.run([sys.executable, "seed_data.py"], capture_output=True, text=True)
print(result.stdout)
if result.returncode != 0:
    print("ERROR:", result.stderr)
    sys.exit(1)

print()
print("Step 2: Starting Uvicorn server...")
print()

# Start uvicorn
server = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app.main:app", "--reload", "--port", "8000"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1
)

print(f"Server PID: {server.pid}")
print()

# Wait for server to start
time.sleep(3)

# Check if server is running
print("Step 3: Verifying server is running...")
try:
    import requests
    response = requests.get("http://localhost:8000/health")
    if response.status_code == 200:
        print("✓ Backend server is running!")
        print("✓ Health check: OK")
        print()
        print("=" * 70)
        print("BACKEND SERVER READY")
        print("=" * 70)
        print()
        print("Available at: http://localhost:8000")
        print("API Docs: http://localhost:8000/docs")
        print()
        print("Waiting for frontend... (backend running in background)")
        print()
        
        # Keep process alive
        server.wait()
    else:
        print(f"✗ Server returned status {response.status_code}")
        sys.exit(1)
except Exception as e:
    print(f"✗ Error: {e}")
    print("Trying to show server output...")
    
    # Show what the server is outputting
    time.sleep(1)
    if server.poll() is None:
        print("✓ Server process is running")
        # Try again
        try:
            response = requests.get("http://localhost:8000/health", timeout=5)
            print("✓ Health check successful")
            server.wait()
        except:
            print("Server started but health check failed")
            print("Output:", server.stdout.read())
    else:
        print("Server process exited")
        print("STDOUT:", server.stdout.read())
        print("STDERR:", server.stderr.read())
