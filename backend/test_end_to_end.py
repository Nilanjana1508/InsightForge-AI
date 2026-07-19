"""
Comprehensive end-to-end testing script for InsightForge AI
Tests all major workflows and user flows
"""
import requests
import json
import time
from typing import Dict, Any, Optional

BASE_URL = "http://localhost:8000"

class TestRunner:
    def __init__(self):
        self.session_id: Optional[int] = None
        self.document_id: Optional[int] = None
        self.passed = 0
        self.failed = 0
        
    def test(self, name: str, method: str, endpoint: str, **kwargs) -> Optional[Dict[str, Any]]:
        """Run a single API test."""
        url = f"{BASE_URL}{endpoint}"
        try:
            if method == "GET":
                response = requests.get(url, timeout=5)
            elif method == "POST":
                response = requests.post(url, timeout=5, **kwargs)
            elif method == "PUT":
                response = requests.put(url, timeout=5, **kwargs)
            else:
                raise ValueError(f"Unknown method: {method}")
            
            if response.status_code >= 200 and response.status_code < 300:
                print(f"  ✓ {name} ({response.status_code})")
                self.passed += 1
                try:
                    return response.json()
                except:
                    return None
            else:
                print(f"  ✗ {name} ({response.status_code})")
                print(f"    Response: {response.text[:200]}")
                self.failed += 1
                return None
        except Exception as e:
            print(f"  ✗ {name} (Exception: {str(e)[:100]})")
            self.failed += 1
            return None
    
    def run_all_tests(self):
        """Run complete test suite."""
        print()
        print("=" * 70)
        print("INSIGHTFORGE AI - END-TO-END TESTING")
        print("=" * 70)
        print()
        
        # Test 1: Health Check
        print("TEST 1: Health & Connectivity")
        print("-" * 70)
        self.test("Health Check", "GET", "/health")
        self.test("Root Endpoint", "GET", "/")
        print()
        
        # Test 2: Dashboard - List Sessions
        print("TEST 2: Dashboard - List Sessions")
        print("-" * 70)
        sessions_data = self.test("Get All Sessions", "GET", "/dashboard/sessions")
        
        if sessions_data and len(sessions_data) > 0:
            print(f"  Found {len(sessions_data)} sessions")
            self.session_id = sessions_data[0]["id"]
            print(f"  Using session ID: {self.session_id}")
        print()
        
        # Test 3: Dashboard - Get Single Session
        if self.session_id:
            print("TEST 3: Dashboard - View Session Details")
            print("-" * 70)
            session_data = self.test(
                f"Get Session {self.session_id}",
                "GET",
                f"/dashboard/session/{self.session_id}"
            )
            if session_data:
                print(f"  Project: {session_data.get('project_name', 'N/A')}")
                print(f"  Status: {session_data.get('status', 'N/A')}")
                print(f"  Type: {session_data.get('analysis_type', 'N/A')}")
            print()
        
        # Test 4: Create New Session
        print("TEST 4: Create New Session")
        print("-" * 70)
        new_session_data = self.test(
            "Create Session",
            "POST",
            "/session",
            json={
                "project_name": "E2E Test Project",
                "description": "End-to-end testing session",
                "analysis_type": "Sentiment Analysis",
                "priority": "High"
            },
            headers={"Content-Type": "application/json"}
        )
        if new_session_data:
            test_session_id = new_session_data.get("id")
            print(f"  Created session ID: {test_session_id}")
            print()
            
            # Test 5: Upload Document
            print("TEST 5: Upload Document")
            print("-" * 70)
            
            # Create a test file
            test_file_content = b"This is a test document for analysis."
            files = {"files": ("test_document.txt", test_file_content, "text/plain")}
            
            try:
                upload_response = requests.post(
                    f"{BASE_URL}/upload/{test_session_id}",
                    files=files,
                    timeout=10
                )
                if upload_response.status_code >= 200 and upload_response.status_code < 300:
                    print(f"  ✓ Upload Document ({upload_response.status_code})")
                    self.passed += 1
                    upload_data = upload_response.json()
                    print(f"  Uploaded file: {upload_data.get('files', [{}])[0].get('filename', 'N/A')}")
                else:
                    print(f"  ✗ Upload Document ({upload_response.status_code})")
                    self.failed += 1
            except Exception as e:
                print(f"  ✗ Upload Document (Exception: {str(e)[:100]})")
                self.failed += 1
            
            print()
            
            # Test 6: Run Analysis
            print("TEST 6: Run Analysis")
            print("-" * 70)
            self.test(
                "Trigger Analysis",
                "POST",
                f"/analysis/{test_session_id}",
                json={},
                headers={"Content-Type": "application/json"}
            )
            print()
        
        # Test 7: Chat Endpoint
        if self.session_id:
            print("TEST 7: Chat Interface")
            print("-" * 70)
            self.test(
                "Send Chat Message",
                "POST",
                f"/chat/{self.session_id}",
                json={"question": "What are the main themes in this analysis?"},
                headers={"Content-Type": "application/json"}
            )
            print()
        
        # Test 8: Report Generation
        if self.session_id:
            print("TEST 8: Report Generation")
            print("-" * 70)
            self.test(
                "Generate Report",
                "GET",
                f"/report/{self.session_id}"
            )
            print()
        
        # Test 9: API Documentation
        print("TEST 9: API Documentation")
        print("-" * 70)
        self.test("Swagger Docs", "GET", "/docs")
        self.test("ReDoc Docs", "GET", "/redoc")
        self.test("OpenAPI Schema", "GET", "/openapi.json")
        print()
        
        # Summary
        print("=" * 70)
        print("TEST SUMMARY")
        print("=" * 70)
        print(f"✓ Passed: {self.passed}")
        print(f"✗ Failed: {self.failed}")
        print(f"Total:   {self.passed + self.failed}")
        print()
        
        if self.failed == 0:
            print("✓ ALL TESTS PASSED!")
            print()
            print("The application is working end-to-end!")
            return True
        else:
            print(f"✗ {self.failed} test(s) failed")
            print()
            print("Check the errors above and verify backend is running")
            return False

if __name__ == "__main__":
    print()
    print("Waiting for backend to be ready...")
    print()
    
    # Wait for backend to be ready
    max_retries = 10
    for i in range(max_retries):
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=2)
            if response.status_code == 200:
                print(f"✓ Backend is ready!")
                break
        except:
            print(f"  Attempt {i+1}/{max_retries}...")
            time.sleep(1)
    else:
        print()
        print("✗ Backend not responding!")
        print(f"Make sure backend is running on {BASE_URL}")
        print()
        print("Start backend with:")
        print("  cd backend")
        print("  python -m uvicorn app.main:app --reload")
        import sys
        sys.exit(1)
    
    # Run tests
    runner = TestRunner()
    success = runner.run_all_tests()
    
    if not success:
        import sys
        sys.exit(1)
