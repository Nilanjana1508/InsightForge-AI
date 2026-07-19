#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Simple test to verify backend imports work."""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    from app.main import app
    print("[OK] Backend app imports successfully")
    print(f"[OK] App title: {app.title}")
    print(f"[OK] App version: {app.version}")
    
    # Check routes
    routes = []
    for route in app.routes:
        if hasattr(route, 'path'):
            routes.append(route.path)
    
    print(f"[OK] Total routes registered: {len(routes)}")
    print(f"[OK] Routes: {sorted(set(routes))}")
    
except Exception as e:
    print(f"[ERROR] Backend import failed: {e}")
    import traceback
    traceback.print_exc()
