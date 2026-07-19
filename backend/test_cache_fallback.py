#!/usr/bin/env python3
"""Test chat and report endpoints with cache fallback"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"

print("=" * 70)
print("TESTING CHAT AND REPORT WITH CACHE FALLBACK")
print("=" * 70)

# Wait for server
print("\nWaiting for server to be ready...")
time.sleep(2)

# Test 1: Health check
print("\n1. Health Check...")
try:
    r = requests.get(f"{BASE_URL}/health", timeout=5)
    print(f"   Status: {r.status_code} - OK")
except Exception as e:
    print(f"   ERROR: {e}")
    exit(1)

# Test 2: Chat with cache fallback
print("\n2. Testing Chat with Cache Fallback...")
print("   Sending: POST /chat/12 with question 'What is the main topic?'")
try:
    payload = {"question": "What is the main topic?"}
    r = requests.post(
        f"{BASE_URL}/chat/12",
        json=payload,
        timeout=10
    )
    print(f"   Status: {r.status_code}")
    if r.status_code == 200:
        resp = r.json()
        answer = resp.get('answer', '')
        if '[Cached Response]' in answer:
            print(f"   Result: SUCCESS (using cache)")
            print(f"   Preview: {answer[:100]}...")
        else:
            print(f"   Result: SUCCESS (fresh from API)")
            print(f"   Preview: {answer[:100]}...")
    else:
        print(f"   Result: FAILED")
        print(f"   Response: {r.text[:200]}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 3: Report with cache fallback
print("\n3. Testing Report with Cache Fallback...")
print("   Sending: GET /report/12")
try:
    r = requests.get(
        f"{BASE_URL}/report/12",
        timeout=10
    )
    print(f"   Status: {r.status_code}")
    if r.status_code == 200:
        resp = r.json()
        report = resp.get('report', '')
        if '[Cached Report]' in report:
            print(f"   Result: SUCCESS (using cache)")
            print(f"   Preview: {report[:100]}...")
        else:
            print(f"   Result: SUCCESS (fresh from API)")
            print(f"   Preview: {report[:100]}...")
    else:
        print(f"   Result: FAILED")
        print(f"   Response: {r.text[:200]}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 4: Another question with cache
print("\n4. Testing Chat with Different Question (cache will miss)...")
print("   Sending: POST /chat/12 with question 'What are the recommendations?'")
try:
    payload = {"question": "What are the recommendations?"}
    r = requests.post(
        f"{BASE_URL}/chat/12",
        json=payload,
        timeout=10
    )
    print(f"   Status: {r.status_code}")
    if r.status_code == 200:
        resp = r.json()
        answer = resp.get('answer', '')
        print(f"   Result: SUCCESS")
        print(f"   Preview: {answer[:100]}...")
    else:
        print(f"   Result: {r.status_code} - Checking if cache miss or API error")
        print(f"   Response: {r.text[:200]}")
except Exception as e:
    print(f"   ERROR: {e}")

print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
print("\nSummary:")
print("- Endpoints with cached data should return 200 OK with responses")
print("- Endpoints with fresh data will be cached for future requests")
print("- If API quota is exhausted, cache provides fallback responses")
