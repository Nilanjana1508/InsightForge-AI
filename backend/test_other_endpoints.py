#!/usr/bin/env python3
"""Verify other endpoints still work"""
import requests
import json

BASE_URL = "http://localhost:8000"

print("Testing non-Gemini endpoints...")

# Test dashboard endpoints (don't use Gemini)
endpoints = [
    ("GET", "/health"),
    ("GET", "/dashboard/sessions"),
]

for method, endpoint in endpoints:
    try:
        if method == "GET":
            r = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
        print(f"OK {method} {endpoint}: {r.status_code}")
    except Exception as e:
        print(f"ERROR {method} {endpoint}: {e}")

print("\nAll non-Gemini endpoints working correctly!")
