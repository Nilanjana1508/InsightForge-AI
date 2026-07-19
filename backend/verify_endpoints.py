#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Comprehensive backend API verification."""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    from app.main import app
    from fastapi.routing import APIRoute, Mount
    
    print("[INFO] Backend API Verification")
    print("=" * 60)
    
    # Get all routes including nested ones from routers
    all_routes = {}
    
    for route in app.routes:
        if isinstance(route, APIRoute):
            path = route.path
            methods = list(route.methods) if hasattr(route, 'methods') else ['GET']
            if path not in all_routes:
                all_routes[path] = []
            all_routes[path].extend(methods)
        elif isinstance(route, Mount):
            # Handle included routers (Mount objects)
            prefix = route.path
            if hasattr(route, 'app') and hasattr(route.app, 'routes'):
                for subroute in route.app.routes:
                    if isinstance(subroute, APIRoute):
                        full_path = f"{prefix}{subroute.path}" if subroute.path != '/' else prefix
                        methods = list(subroute.methods) if hasattr(subroute, 'methods') else ['GET']
                        if full_path not in all_routes:
                            all_routes[full_path] = []
                        all_routes[full_path].extend(methods)
    
    print("\n[API Routes Registered]")
    print("-" * 60)
    
    non_builtin_routes = {k: v for k, v in all_routes.items() 
                          if k not in ['/', '/health', '/docs', '/docs/oauth2-redirect', 
                                      '/openapi.json', '/redoc']}
    
    if non_builtin_routes:
        for path, methods in sorted(non_builtin_routes.items()):
            print(f"  {path:<40} {', '.join(sorted(methods))}")
    else:
        print("  (No custom routes found)")
    
    print("\n[All Routes (including built-in)]")
    print("-" * 60)
    for path, methods in sorted(all_routes.items()):
        print(f"  {path:<40} {', '.join(sorted(methods))}")
    
    print("\n[Database & Models]")
    print("-" * 60)
    
    try:
        from app.models import AnalysisSession, UploadedDocument
        print("  [OK] AnalysisSession model imported")
        print("  [OK] UploadedDocument model imported")
    except Exception as e:
        print(f"  [ERROR] Model import failed: {e}")
    
    try:
        from app.database import create_tables
        print("  [OK] Database functions available")
    except Exception as e:
        print(f"  [ERROR] Database import failed: {e}")
    
    print("\n[Summary]")
    print("=" * 60)
    print(f"Total routes (including built-in): {len(all_routes)}")
    print(f"Custom routes: {len(non_builtin_routes)}")
    
except Exception as e:
    print(f"[ERROR] Verification failed: {e}")
    import traceback
    traceback.print_exc()
