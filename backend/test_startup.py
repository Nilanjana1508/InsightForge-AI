#!/usr/bin/env python
"""Test backend startup and routes."""

import sys
import traceback
from app.main import app
from fastapi.routing import APIRoute

print("=" * 60)
print("BACKEND STARTUP TEST")
print("=" * 60)

try:
    print("\n1. App created successfully")
    print(f"   Title: {app.title}")
    print(f"   Version: {app.version}")
    
    print("\n2. Collecting routes...")
    api_routes = [r for r in app.routes if isinstance(r, APIRoute)]
    print(f"   Total routes: {len(api_routes)}")
    
    print("\n3. Listing all routes:")
    print("   " + "="*70)
    
    routes_by_prefix = {}
    for route in sorted(api_routes, key=lambda r: r.path):
        methods = sorted(list(route.methods)) if route.methods else []
        method_str = ", ".join(methods)
        
        # Extract prefix for grouping
        parts = route.path.split("/")
        prefix = "/" + parts[1] if len(parts) > 1 else "/"
        
        if prefix not in routes_by_prefix:
            routes_by_prefix[prefix] = []
        
        routes_by_prefix[prefix].append((route.path, method_str))
    
    for prefix in sorted(routes_by_prefix.keys()):
        print(f"\n   {prefix}:")
        for path, methods in sorted(routes_by_prefix[prefix]):
            print(f"     {path:45} {methods}")
    
    print("\n" + "="*70)
    
    # Check for required endpoints
    required_endpoints = {
        "/session": ["POST", "GET"],
        "/session/{session_id}": ["GET", "PUT", "DELETE"],
        "/upload/{session_id}": ["POST"],
        "/upload/{document_id}": ["DELETE"],
        "/analysis/{session_id}": ["POST"],
        "/chat/{session_id}": ["POST"],
        "/report/{session_id}": ["GET"],
        "/dashboard/sessions": ["GET"],
        "/dashboard/session/{session_id}": ["GET"],
    }
    
    print("\n4. Checking required endpoints:")
    print("   " + "="*70)
    
    all_paths = {}
    for route in api_routes:
        all_paths[route.path] = sorted(list(route.methods)) if route.methods else []
    
    missing = []
    for required_path, required_methods in required_endpoints.items():
        # Normalize path for prefixes
        if required_path.startswith("/"):
            if required_path.startswith("/upload") and "/" in required_path[8:]:
                check_path = required_path  # /upload/{session_id} or /upload/{document_id}
            elif required_path.startswith("/dashboard"):
                check_path = required_path
            elif required_path.startswith("/session"):
                check_path = required_path
            elif required_path.startswith("/analysis"):
                check_path = required_path
            elif required_path.startswith("/chat"):
                check_path = required_path
            elif required_path.startswith("/report"):
                check_path = required_path
            else:
                check_path = required_path
        
        # Find matching routes (accounting for path parameters)
        found = False
        for route_path, route_methods in all_paths.items():
            if route_path == check_path or route_path.replace("{", "{").replace("}", "}") == check_path:
                found = True
                missing_methods = [m for m in required_methods if m not in route_methods]
                if missing_methods:
                    print(f"   ✗ {check_path}: Missing methods {missing_methods}")
                else:
                    print(f"   ✓ {check_path}: {', '.join(required_methods)}")
                break
        
        if not found:
            print(f"   ✗ {check_path}: NOT FOUND")
            missing.append(check_path)
    
    if missing:
        print(f"\n   ERROR: {len(missing)} endpoints missing!")
        sys.exit(1)
    
    print("\n" + "="*70)
    print("\n[SUCCESS] Backend structure is valid and ready!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n[ERROR] Backend startup failed!")
    print(f"\nError: {e}")
    traceback.print_exc()
    sys.exit(1)
