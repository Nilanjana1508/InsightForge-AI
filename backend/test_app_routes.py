#!/usr/bin/env python
"""Test app routing."""

from app.main import app
from fastapi.routing import APIRoute

print("All routes in app:")
for route in app.routes:
    if isinstance(route, APIRoute):
        methods = ", ".join(route.methods) if route.methods else "N/A"
        print(f"  {route.path:40} [{methods}] - {route.name}")
    else:
        print(f"  {type(route).__name__}: {getattr(route, 'path', 'N/A')}")

print(f"\nTotal routes: {len(app.routes)}")

# List ALL routes (including built-in docs)
print("\nAll routes (including built-in):")
for route in app.routes:
    print(f"  {route}")
