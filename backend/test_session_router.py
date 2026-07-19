#!/usr/bin/env python
"""Test if there's an import issue with Session."""

import sys
sys.path.insert(0, '.')

print("Testing the session router...")

# Try a simple import
try:
    from app.api.routes import session as session_module
    print("Session module imported successfully")
    
    print(f"  router type: {type(session_module.router)}")
    print(f"  router.routes: {session_module.router.routes}")
    print(f"  Number of routes: {len(session_module.router.routes)}")
    
    for route in session_module.router.routes:
        print(f"    - {route.path} {route.methods} - {route.name}")
    
    # Try to instantiate a simple FastAPI app and add this router
    from fastapi import FastAPI
    
    test_app = FastAPI()
    print("\n  Adding router to test app...")
    test_app.include_router(session_module.router, prefix="/session")
    
    # Check routes
    from fastapi.routing import APIRoute
    routes = [r for r in test_app.routes if isinstance(r, APIRoute)]
    print(f"  Routes after include_router: {len(routes)}")
    for route in routes:
        print(f"    - {route.path} {route.methods}")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
