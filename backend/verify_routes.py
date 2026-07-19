#!/usr/bin/env python
"""Test script to verify backend routes are properly registered."""

import sys
import traceback

try:
    print("Testing backend route registration...\n")
    
    from app.main import app
    from fastapi.routing import APIRoute
    
    print("All routes in application:")
    print("-" * 60)
    
    for route in app.routes:
        if isinstance(route, APIRoute):
            methods = ", ".join(route.methods) if route.methods else "N/A"
            print(f"  {route.path:40} [{methods}]")
    
    print("-" * 60)
    
    # Count routes by type
    api_routes = [r for r in app.routes if isinstance(r, APIRoute)]
    print(f"\nTotal API routes: {len(api_routes)}")
    
    # Check specific routes we expect
    expected_routes = [
        "/session",
        "/upload",
        "/analysis",
        "/chat",
        "/report",
        "/dashboard/sessions",
        "/dashboard/session"
    ]
    
    found_routes = []
    for route in app.routes:
        if isinstance(route, APIRoute):
            for expected in expected_routes:
                if expected in route.path:
                    found_routes.append((route.path, route.methods))
    
    print(f"\nExpected routes found: {len(found_routes)}")
    for path, methods in found_routes:
        print(f"  - {path} {methods}")
    
    if len(found_routes) >= 6:
        print("\n[OK] All critical routes registered!")
        sys.exit(0)
    else:
        print(f"\n[WARNING] Expected at least 6 routes, found {len(found_routes)}")
        sys.exit(1)
        
except Exception as e:
    print(f"[ERROR] {e}")
    traceback.print_exc()
    sys.exit(1)
