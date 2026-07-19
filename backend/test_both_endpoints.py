#!/usr/bin/env python3
"""Test both chat and report endpoints"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"

print("=" * 60)
print("TESTING CHAT AND REPORT ENDPOINTS")
print("=" * 60)

# Give server time to start
print("\nWaiting for server...")
time.sleep(2)

# Test 1: Check health
print("\n1. Testing health endpoint...")
try:
    r = requests.get(f"{BASE_URL}/health", timeout=5)
    print(f"   Status: {r.status_code}")
    print(f"   Response: {r.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 2: Get sessions
print("\n2. Getting available sessions...")
try:
    r = requests.get(f"{BASE_URL}/dashboard/sessions", timeout=5)
    print(f"   Status: {r.status_code}")
    sessions = r.json()
    print(f"   Sessions: {len(sessions)} available")
    if sessions:
        print(f"   First session ID: {sessions[0]['id']}")
        session_id = sessions[0]['id']
    else:
        print("   ERROR: No sessions available!")
        session_id = None
except Exception as e:
    print(f"   ERROR: {e}")
    session_id = None

if session_id:
    # Test 3: Test chat endpoint
    print(f"\n3. Testing chat endpoint with session {session_id}...")
    try:
        payload = {"question": "What is the main topic of this document?"}
        r = requests.post(
            f"{BASE_URL}/chat/{session_id}",
            json=payload,
            timeout=30
        )
        print(f"   Status: {r.status_code}")
        if r.status_code == 200:
            resp = r.json()
            print(f"   SUCCESS! Response preview: {resp.get('answer', '')[:100]}...")
        else:
            print(f"   FAILED! Response: {r.text[:200]}")
    except Exception as e:
        print(f"   ERROR: {e}")

    # Test 4: Test report endpoint
    print(f"\n4. Testing report endpoint with session {session_id}...")
    try:
        r = requests.get(
            f"{BASE_URL}/report/{session_id}",
            timeout=30
        )
        print(f"   Status: {r.status_code}")
        if r.status_code == 200:
            resp = r.json()
            print(f"   SUCCESS! Report preview: {resp.get('report', '')[:100]}...")
        else:
            print(f"   FAILED! Response: {r.text[:200]}")
    except Exception as e:
        print(f"   ERROR: {e}")

print("\n" + "=" * 60)
print("TESTING COMPLETE")
print("=" * 60)
