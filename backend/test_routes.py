#!/usr/bin/env python
"""Direct test of routing setup."""

import sys
sys.path.insert(0, '.')

# Import the app
from app.main import app
from fastapi.routing import APIRoute

# Get all routes
print("Attempting to get all routes from the app...")

routes = []
for route in app.routes:
    if isinstance(route, APIRoute):
        print(f"  Found: {route.path:50} {route.methods}")
        routes.append(route)

print(f"\nTotal API routes found: {len(routes)}")

if len(routes) < 10:
    print("\nERROR: Not enough routes! Expected at least 12-15 routes but got", len(routes))
    print("\nDEBUG: Checking if routers are imported correctly...")
    
    # Try importing routers directly
    try:
        from app.api.routes import session, upload, analysis, chat, report, dashboard
        print("  All routers imported successfully")
        
        print(f"\n  Session router has {len(session.router.routes)} routes")
        for route in session.router.routes:
            print(f"    - {route}")
    except Exception as e:
        print(f"  ERROR importing routers: {e}")
        import traceback
        traceback.print_exc()
else:
    print("\nSUCCESS: All routes registered correctly!")
    print("\nRegistered routes:")
    for route in sorted(routes, key=lambda r: r.path):
        methods = ', '.join(sorted(route.methods)) if route.methods else 'N/A'
        print(f"  {route.path:45} {methods}")
