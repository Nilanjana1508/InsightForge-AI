#!/usr/bin/env python
"""Test if there's an exception during include_router."""

import sys
sys.path.insert(0, '.')
import traceback

print("Testing include_router with exception handling...")

try:
    from fastapi import FastAPI
    from app.api.routes import session as session_module
    
    test_app = FastAPI()
    print("Created FastAPI app")
    
    print(f"Session router has {len(session_module.router.routes)} routes")
    for route in session_module.router.routes:
        print(f"  - {route.path} {route.methods} - {route.name}")
    
    print("\nAttempting to include_router...")
    test_app.include_router(session_module.router, prefix="/session")
    print("include_router succeeded")
    
    # Check routes in the app
    from fastapi.routing import APIRoute
    routes = [r for r in test_app.routes if isinstance(r, APIRoute)]
    print(f"\nRoutes in app: {len(routes)}")
    for route in routes:
        print(f"  - {route.path} {route.methods}")
    
except Exception as e:
    print(f"\nEXCEPTION CAUGHT!")
    print(f"Error: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
