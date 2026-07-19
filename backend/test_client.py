#!/usr/bin/env python
"""Test the app with FastAPI TestClient."""

import sys
sys.path.insert(0, '.')

from fastapi.testclient import TestClient
from app.main import app

print("Creating TestClient...")
client = TestClient(app)

print("\nTesting endpoints:")

# Test root
print("\n1. GET /")
try:
    response = client.get("/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test health
print("\n2. GET /health")
try:
    response = client.get("/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test session endpoints
print("\n3. POST /session")
try:
    response = client.post("/session", json={
        "project_name": "Test Project",
        "analysis_type": "sentiment",
        "priority": "high"
    })
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test dashboard
print("\n4. GET /dashboard/sessions")
try:
    response = client.get("/dashboard/sessions")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Get openapi schema
print("\n5. GET /openapi.json (to check registered routes)")
try:
    response = client.get("/openapi.json")
    if response.status_code == 200:
        data = response.json()
        print(f"   Status: 200")
        print(f"   Number of paths: {len(data.get('paths', {}))}")
        print(f"   Paths:")
        for path in sorted(data.get('paths', {}).keys()):
            methods = list(data['paths'][path].keys())
            print(f"     {path:50} {methods}")
    else:
        print(f"   Status: {response.status_code}")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()
