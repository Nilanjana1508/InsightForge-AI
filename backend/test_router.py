#!/usr/bin/env python
"""Test if router actually has routes."""

from app.api.routes import session

print(f"Session router object: {session.router}")
print(f"Session router routes: {session.router.routes}")
print(f"Number of routes: {len(session.router.routes)}")

for i, route in enumerate(session.router.routes):
    print(f"  Route {i}: {route}")
    if hasattr(route, 'path'):
        print(f"    Path: {route.path}")
    if hasattr(route, 'methods'):
        print(f"    Methods: {route.methods}")
