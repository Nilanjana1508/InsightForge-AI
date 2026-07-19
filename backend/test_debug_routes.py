#!/usr/bin/env python
"""Debug what's happening with routes."""

import sys
sys.path.insert(0, '.')

from fastapi import FastAPI
from app.api.routes import session as session_module

test_app = FastAPI()
print(f"Initial app routes: {len(test_app.routes)}")
for i, route in enumerate(test_app.routes):
    print(f"  [{i}] {route}")

print("\nIncluding session router...")
test_app.include_router(session_module.router, prefix="/session")

print(f"\nAfter include_router: {len(test_app.routes)} routes")
for i, route in enumerate(test_app.routes):
    print(f"  [{i}] {type(route).__name__}: {route}")
    if hasattr(route, 'path'):
        print(f"      path={route.path}, methods={getattr(route, 'methods', 'N/A')}")

# Try to get APIRoute specifically
from fastapi.routing import APIRoute
api_routes = [r for r in test_app.routes if isinstance(r, APIRoute)]
print(f"\nAPIRoute instances: {len(api_routes)}")
for route in api_routes:
    print(f"  - {route.path} {route.methods}")
