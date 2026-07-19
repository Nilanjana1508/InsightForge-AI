#!/usr/bin/env python
"""Test script to verify backend can start."""

import sys
import traceback

try:
    print("Testing backend imports...")
    
    # Test core imports
    print("  - Importing FastAPI...")
    from fastapi import FastAPI
    
    print("  - Importing database...")
    from app.database import create_tables, engine
    
    print("  - Importing models...")
    from app.models import AnalysisSession, UploadedDocument
    
    print("  - Importing routes...")
    from app.api.routes import session, upload, analysis, chat, report, dashboard
    
    print("  - Importing main app...")
    from app.main import app
    
    print("\nAll imports successful!")
    
    # Test app structure
    print("\nVerifying app structure...")
    print(f"  - App title: {app.title}")
    print(f"  - App version: {app.version}")
    print(f"  - Routes registered: {len(app.routes)}")
    
    # List routes
    print("\nRegistered routes:")
    for route in app.routes:
        if hasattr(route, 'path') and hasattr(route, 'methods'):
            print(f"  - {route.path} {route.methods}")
    
    print("\n[OK] Backend is ready to start!")
    sys.exit(0)
    
except Exception as e:
    print(f"\n[ERROR] {e}")
    traceback.print_exc()
    sys.exit(1)
