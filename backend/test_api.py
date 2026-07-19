"""
Test the backend API endpoints to verify they work correctly.
"""
import time
import subprocess
import sys
import requests

def test_api():
    """Test all backend API endpoints."""
    BASE_URL = "http://localhost:8000"
    
    print("Testing InsightForge AI Backend API")
    print("=" * 60)
    
    # Test 1: Root endpoint
    try:
        resp = requests.get(f"{BASE_URL}/")
        print(f"✓ GET / : {resp.status_code}")
        print(f"  Response: {resp.json()}")
    except Exception as e:
        print(f"✗ GET / : {e}")
    
    # Test 2: Health check
    try:
        resp = requests.get(f"{BASE_URL}/health")
        print(f"✓ GET /health : {resp.status_code}")
    except Exception as e:
        print(f"✗ GET /health : {e}")
    
    # Test 3: List sessions (the one that was failing)
    try:
        resp = requests.get(f"{BASE_URL}/dashboard/sessions")
        print(f"✓ GET /dashboard/sessions : {resp.status_code}")
        data = resp.json()
        print(f"  Found {len(data)} sessions")
        if data:
            print(f"  First session: {data[0]['project_name']}")
    except Exception as e:
        print(f"✗ GET /dashboard/sessions : {e}")
    
    print("\n" + "=" * 60)
    print("API tests completed!")

if __name__ == "__main__":
    print("Make sure backend is running on http://localhost:8000")
    print("Waiting for server...")
    time.sleep(2)
    test_api()
