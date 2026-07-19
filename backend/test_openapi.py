#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Test backend routes via OpenAPI schema."""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    from app.main import app
    import json
    
    print("[INFO] Backend Route Verification via OpenAPI")
    print("=" * 60)
    
    # Get OpenAPI schema
    openapi_schema = app.openapi()
    
    if not openapi_schema:
        print("[ERROR] Could not generate OpenAPI schema")
        sys.exit(1)
    
    print(f"\n[OpenAPI Title] {openapi_schema.get('info', {}).get('title')}")
    print(f"[OpenAPI Version] {openapi_schema.get('info', {}).get('version')}")
    
    # Get paths from schema
    paths = openapi_schema.get('paths', {})
    
    print(f"\n[Total Paths] {len(paths)}")
    print("\n[Paths Registered]")
    print("-" * 60)
    
    # Filter out built-in paths
    custom_paths = {k: v for k, v in paths.items() 
                    if k not in ['/docs', '/docs/oauth2-redirect', '/openapi.json', '/redoc']}
    
    for path in sorted(custom_paths.keys()):
        methods = list(paths[path].keys())
        print(f"  {path:<40} {', '.join(sorted(methods)).upper()}")
    
    print("\n[Expected Frontend Endpoints]")
    print("-" * 60)
    
    expected = [
        '/session',
        '/session/{session_id}',
        '/upload/{session_id}',
        '/analysis/{session_id}',
        '/chat/{session_id}',
        '/report/{session_id}',
        '/dashboard/sessions',
        '/dashboard/session/{session_id}',
    ]
    
    found = []
    missing = []
    
    for endpoint in expected:
        # Check if endpoint exists (with path parameter variations)
        found_match = False
        for registered_path in custom_paths.keys():
            # Simple path matching
            if endpoint.replace('{session_id}', '{') in registered_path or \
               registered_path.replace('{session_id}', '{') == endpoint.replace('{session_id}', '{'):
                found.append(endpoint)
                found_match = True
                break
        
        if not found_match and endpoint in custom_paths:
            found.append(endpoint)
            found_match = True
        
        if not found_match:
            missing.append(endpoint)
    
    print(f"\nFound: {len(found)}/{len(expected)}")
    for endpoint in sorted(found):
        print(f"  [OK] {endpoint}")
    
    if missing:
        print(f"\nMissing: {len(missing)}/{len(expected)}")
        for endpoint in sorted(missing):
            print(f"  [MISSING] {endpoint}")
    
    print("\n[Summary]")
    print("=" * 60)
    print(f"Status: {'PASS' if not missing else 'FAIL'}")
    
except Exception as e:
    print(f"[ERROR] Test failed: {e}")
    import traceback
    traceback.print_exc()
